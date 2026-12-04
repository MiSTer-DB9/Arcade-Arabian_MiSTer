#!/usr/bin/env python3
"""Generate MRAs for the Arabian core straight from MAME source. Engine: RodimusCoresMaster_MiSTer/tools/mra_lib.py
(its docstring has the release layout, the ioctl index map and the game-ID block).

Usage:
    gen_mra.py <releases_dir> [set ...]      (no sets: every supported set)
    gen_mra.py --check                       every GAME() in DRIVERS accounted for, every ROM_START parsed
"""
import sys
sys.path.insert(0, "/Work/Projects/RodimusCoresMaster_MiSTer/tools")
import mra_lib


class Core(mra_lib.Core):
    RBF = "Arabian"
    DRIVERS = ["arabian.cpp"]
    MACRO_HEADERS = []
    CLK_HZ, FRAME_HZ = 12_000_000, 6_000_000 / (384 * 264)   # CLK_12M (hiscore clock); 6 MHz pixel, 384 x 264
    ART_NATIVE = (256, 234)                                    # visible H 0-255, V 11-244
    REGIONS = {                                                # index 0 layout (arabian_dispatcher.sv)
        "maincpu": (0x00000, 0x8000),                          # rom0-3, 4 x 8 KB
        "gfx1":    (0x08000, 0x8000),                          # gfx_plane_lo (0x8000-0xBFFF) / _hi (0xC000-0xFFFF)
        "mcu":     (0x10000, 0x0800),                          # mcu_prog (MB8841)
    }
    SUPPORTED = {("arabian", "empty_init"): 0}
    HISCORE_INIT_FRAME = {"arabian": 26, "arabiana": 26}       # MAME write tap 2026-12-04: clear f24, default table f26
    FOUR_PLAYERS = False
    PORTS = [("IN0",), ("DSW1",), ("COM0",), ("COM1",), ("COM2",), ("COM3",), ("COM4",), ("COM5",)]
    PORT_SLOTS = 8                                             # IN0, DSW1 (Z80); COM0-COM5 (MB8841 K / R ports)


if __name__ == "__main__":
    Core().main(sys.argv)
