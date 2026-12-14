"""Regression tests for Unreal Engine 4.22's four-name pak footer (JUMP FORCE)."""
from pathlib import Path
import io
import struct
import sys
import unittest

sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'gfx/tools'))
import uepak


class PakV8Footer(unittest.TestCase):
    def test_four_name_footer_at_ac_from_end(self):
        names = (b'Zlib', b'', b'', b'')
        methods = b''.join(n.ljust(32, b'\0') for n in names)
        # UE 4.22 places the v8 magic 0xac bytes from EOF. Four method-name
        # slots are present; the reader's fifth slot is empty.
        footer = (
            bytes(16) + b'\0' +
            struct.pack('<IIQQ', uepak.PAK_MAGIC, 8, 0, 0) +
            bytes(20) + methods + bytes(4)
        )
        self.assertEqual(len(footer), 0xac + 21)
        with io.BytesIO(footer) as f:
            self.assertEqual(uepak.magic_back(f), (0xac, 8))
            self.assertEqual(uepak.footer(f), (0, 0, 0, ['Zlib', '', '', '', ''], 8))


if __name__ == '__main__':
    unittest.main()
