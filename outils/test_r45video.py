"""Tests des fonctions pures de r45video (python -m unittest test_r45video)."""
import unittest
from pathlib import Path
import tempfile

import r45video as r


class KeepSegments(unittest.TestCase):
    def test_garde_la_parole_et_retire_les_silences(self):
        keep = r.keep_segments(8.0, [(2.0, 4.0), (6.0, 7.0)], margin=0.2)
        self.assertEqual(keep, [(0.0, 2.2), (3.8, 6.2), (6.8, 8.0)])

    def test_aucun_silence_garde_tout(self):
        self.assertEqual(r.keep_segments(5.0, [], 0.2), [(0.0, 5.0)])

    def test_silence_final_ouvert(self):
        keep = r.keep_segments(5.0, [(3.0, float("inf"))], 0.2)
        self.assertEqual(keep, [(0.0, 3.2)])


class Subtitles(unittest.TestCase):
    def test_format_srt(self):
        self.assertEqual(r.srt_time(3723.456), "01:02:03,456")

    def test_corrections_metier(self):
        fixes = [("placaux", "placo"), ("ipéenne", "IPN")]
        self.assertEqual(r.apply_fixes("Pose des placaux et de l'ipéenne", fixes),
                         "Pose des placo et de l'IPN")


class SafeOutput(unittest.TestCase):
    def test_refuse_d_ecraser_l_original(self):
        with tempfile.TemporaryDirectory() as tmp:
            src = Path(tmp) / "rush.mp4"
            src.write_bytes(b"x")
            with self.assertRaises(r.R45Error):
                r.safe_output(src, src, overwrite=True)

    def test_refuse_une_sortie_existante_sans_option(self):
        with tempfile.TemporaryDirectory() as tmp:
            out = Path(tmp) / "out.mp4"
            out.write_bytes(b"x")
            with self.assertRaises(r.R45Error):
                r.safe_output(None, out, overwrite=False)


class AudioForWhisper(unittest.TestCase):
    def test_decode_16k_mono_par_ffmpeg_sans_pyav(self):
        try:
            import numpy  # noqa: F401  (installé avec faster-whisper)
        except ImportError:
            self.skipTest("numpy absent : test réservé à l'environnement sous-titres")
        import subprocess
        with tempfile.TemporaryDirectory() as tmp:
            wav = Path(tmp) / "bip.wav"
            subprocess.run(["ffmpeg", "-loglevel", "error", "-f", "lavfi", "-i", "sine=f=440:d=2:sample_rate=44100",
                            "-ac", "2", str(wav)], check=True)
            samples = r.load_audio_16k(wav)
            self.assertEqual(samples.dtype.name, "float32")
            self.assertAlmostEqual(len(samples) / 16000, 2.0, delta=0.05)


class Quality(unittest.TestCase):
    def test_verdict_sombre_et_court(self):
        info = {"duree_s": 1.0}
        self.assertEqual(r.verdict(info, 40, 3), "trop court, sombre")


if __name__ == "__main__":
    unittest.main()
