import json

NB_PATH = 'adoption_prediction.ipynb'

def add_cells(cells_list):
    """Add cells to the notebook. Each cell is a dict with 'type' ('md' or 'code') and 'source' (string)."""
    with open(NB_PATH, 'r', encoding='utf-8') as f:
        nb = json.load(f)
    
    for cell in cells_list:
        cell_type = 'markdown' if cell['type'] == 'md' else 'code'
        new_cell = {
            'cell_type': cell_type,
            'metadata': {},
            'source': cell['source'].split('\n')
        }
        # Add newlines to all lines except the last
        new_cell['source'] = [line + '\n' for line in new_cell['source'][:-1]] + [new_cell['source'][-1]]
        
        if cell_type == 'code':
            new_cell['execution_count'] = None
            new_cell['outputs'] = []
        
        nb['cells'].append(new_cell)
    
    with open(NB_PATH, 'w', encoding='utf-8') as f:
        json.dump(nb, f, ensure_ascii=False, indent=1)
    
    print(f"Added {len(cells_list)} cells. Total: {len(nb['cells'])} cells.")
