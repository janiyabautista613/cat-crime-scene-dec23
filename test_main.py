# SPDX-License-Identifier: MIT
"""Tests for the Cat Crime Scene entry.

Checks the gate contract from the bounty rules: ``entry.png`` is a
whole PNG, exactly 1024x1024 pixels, at most 1 MiB, and the program
copies the bundled artwork byte-for-byte into the output directory.
Standard library only; PNG dimensions are read from the IHDR chunk.
"""

import hashlib
import os
import struct
import subprocess
import sys
import tempfile
import unittest

HERE = os.path.dirname(os.path.abspath(__file__))
SOURCE_IMAGE = os.path.join(HERE, "assets", "entry.png")
MAX_BYTES = 1_048_576  # 1 MiB gate limit
EXPECTED_WIDTH = 1024
EXPECTED_HEIGHT = 1024
PNG_SIGNATURE = b"\x89PNG\r\n\x1a\n"


def sha256_of(path: str) -> str:
    digest = hashlib.sha256()
    with open(path, "rb") as handle:
        for chunk in iter(lambda: handle.read(65_536), b""):
            digest.update(chunk)
    return digest.hexdigest()


def png_dimensions(path: str) -> tuple[int, int]:
    with open(path, "rb") as handle:
        header = handle.read(24)
    if header[:8] != PNG_SIGNATURE:
        raise AssertionError("file does not start with the PNG signature")
    if header[12:16] != b"IHDR":
        raise AssertionError("first PNG chunk is not IHDR")
    width, height = struct.unpack(">II", header[16:24])
    return width, height


class GateContractTest(unittest.TestCase):
    def test_source_image_meets_gate(self) -> None:
        self.assertTrue(os.path.isfile(SOURCE_IMAGE))
        self.assertLessEqual(os.path.getsize(SOURCE_IMAGE), MAX_BYTES)
        self.assertEqual(
            png_dimensions(SOURCE_IMAGE),
            (EXPECTED_WIDTH, EXPECTED_HEIGHT),
        )

    def test_program_copies_exact_bytes(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            env = dict(os.environ, MAKEFUN_OUTPUT_DIR=tmp)
            result = subprocess.run(
                [sys.executable, "-P", "-s", os.path.join(HERE, "main.py")],
                env=env,
                capture_output=True,
                text=True,
                timeout=60,
            )
            self.assertEqual(result.returncode, 0, result.stderr)
            produced = os.path.join(tmp, "entry.png")
            self.assertTrue(os.path.isfile(produced))
            self.assertEqual(sha256_of(produced), sha256_of(SOURCE_IMAGE))
            self.assertLessEqual(os.path.getsize(produced), MAX_BYTES)
            self.assertEqual(
                png_dimensions(produced),
                (EXPECTED_WIDTH, EXPECTED_HEIGHT),
            )


if __name__ == "__main__":
    unittest.main()
