"""
Paketlenmiş EXE için kendi kendine test
=======================================
`PaintFormulationAI.exe --self-test <rapor.txt>` arayüz açmadan, geçici bir
veritabanında uygulamanın çekirdeğini uçtan uca çalıştırır:

    proje + hammadde + reçete → test sonucu → ML eğitim verisi →
    model eğitimi (scikit-learn) → tahmin → genetik algoritma optimizasyonu

Amaç: paketten bir kütüphane (scipy, sklearn, pandas...) eksik kalırsa bunu
kullanıcıya ulaşmadan, derleme sırasında yakalamak. Çıkış kodu 0 = başarılı.
"""
import os
import random
import shutil
import sys
import tempfile
import traceback


def run(report_path: str) -> int:
    lines = []

    def log(msg):
        lines.append(msg)

    work = tempfile.mkdtemp(prefix='pfai_selftest_')
    try:
        from src.version import VERSION
        from src.data_handlers.local_db_manager import LocalDBManager
        from src.ml_engine.continuous_learner import ContinuousLearner
        from src.ml_engine.optimizer import MLOptimizer
        import openpyxl  # noqa: F401  (Excel içe/dışa aktarma)
        import pandas  # noqa: F401
        import matplotlib  # noqa: F401
        matplotlib.use('Agg')
        from matplotlib.figure import Figure
        Figure().add_subplot(111).bar(['a'], [1])  # grafik çizimi
        log(f'surum {VERSION}')

        db = LocalDBManager(os.path.join(work, 'db.sqlite'))
        db.initialize()
        pid = db.create_project({'name': 'SelfTest'})
        for name, code, cat, price in [('Recine', 'R', 'binder', 10), ('TiO2', 'P', 'pigment', 25),
                                       ('Su', 'S', 'solvent', 0.1), ('Katki', 'A', 'defoamer', 40)]:
            db.add_material({'name': name, 'code': code, 'category': cat, 'unit_price': price})

        random.seed(0)
        for i in range(8):
            binder, pigment = random.uniform(20, 45), random.uniform(10, 25)
            tid = db.create_formulation(pid, {'formula_code': f'ST-{i}', 'formula_name': 'Konsept'})
            db.replace_trial_components(tid, [
                {'component_name': 'Recine', 'component_type': 'R', 'amount': binder, 'percentage': binder},
                {'component_name': 'TiO2', 'component_type': 'P', 'amount': pigment, 'percentage': pigment},
                {'component_name': 'Su', 'component_type': 'S', 'amount': 99 - binder - pigment,
                 'percentage': 99 - binder - pigment},
                {'component_name': 'Katki', 'component_type': 'A', 'amount': 1, 'percentage': 1},
            ])
            db.update_trial_results(tid, {'gloss': 1.8 * binder, 'opacity': 70 + pigment, 'quality_score': 75})

        rows = db.get_ml_training_data()
        assert len(rows) == 8 and rows[0].get('total_binder_ratio', 0) > 0, 'egitim verisi recete icermiyor'
        log(f'egitim verisi {len(rows)} satir')

        learner = ContinuousLearner(os.path.join(work, 'models'))
        result = learner.train(rows)
        assert result.get('success') and 'gloss' in learner.models, f'egitim basarisiz: {result}'
        log(f"model hedefleri {sorted(learner.models)}")

        optimizer = MLOptimizer(learner, db)
        optimizer.population_size, optimizer.generations = 20, 5
        opt = optimizer.optimize({'gloss': 60})
        assert opt.get('success') and opt.get('suggestions'), f'optimizasyon basarisiz: {opt}'
        log(f"optimizasyon {len(opt['suggestions'])} oneri, en iyi skor {opt['suggestions'][0]['score']}")

        log('SONUC: BASARILI')
        return 0
    except Exception:
        log('SONUC: BASARISIZ')
        log(traceback.format_exc())
        return 1
    finally:
        shutil.rmtree(work, ignore_errors=True)
        with open(report_path, 'w', encoding='utf-8') as f:
            f.write('\n'.join(lines) + '\n')


if __name__ == '__main__':
    sys.exit(run(sys.argv[1] if len(sys.argv) > 1 else 'self_test_report.txt'))
