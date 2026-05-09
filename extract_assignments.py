import json
import glob
import os

with open('all_assignments.txt', 'w', encoding='utf-8') as out:
    for file in sorted(glob.glob('*.ipynb')):
        out.write('=== ' + file + ' ===\n')
        with open(file, 'r', encoding='utf-8') as f:
            nb = json.load(f)
            # The first cell is assumed to be markdown with the problem description
            if len(nb.get('cells', [])) > 0 and nb['cells'][0]['cell_type'] == 'markdown':
                source = ''.join(nb['cells'][0]['source'])
                out.write(source + '\n\n')
            else:
                out.write("No markdown cell found.\n\n")
