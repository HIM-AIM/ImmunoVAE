# Copyright (c) 2026 Center for AI and Intelligent Medicine, HIM-CAS.
# Licensed for non-commercial academic research use only. See LICENSE for details.
"""Run EL training or IM transfer, preparing ESM-2 features automatically."""
import sys
from immunovae.cli import main

if __name__ == '__main__':
    main(['train', *sys.argv[1:]])
