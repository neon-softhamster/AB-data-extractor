import string
import math
import pandas as pd
import numpy as np
from pathlib import Path
import sys



# Add templates here
###############################################################################################
common_sheets = [
    [f'{x + 1}' for x in range(12)],
    [f'Col {x + 1}' for x in range(12)],
    [f'DS26-T{x[0]}mm-{x[1]}-FQ' for x in [('C',1.1),('C',1.2),('C',1),('C',2),('C',3),('T',1),('T',2),('T',3)]],
]
common_cols = [
    [letter for letter in string.ascii_uppercase[:8]],
    [f'{x + 1}' for x in range(8)],
    [f'Row {x + 1}' for x in range(8)],
    [f'pH {(x / 2):.1f}' for x in range(10, 18)],
    [f'pH {x}' for x in [5.63, 6.16, 6.65, 7.13, 7.61, 8.1]],
    [f'pH {x}' for x in [6.0, 6.25, 6.5, 6.67, 6.83, 7.0, 7.5, 8.0]]
]
common_temperatures = [
    {
        'start': 5,
        'end': 95,
        'step': 0.3,
    },
    {
        'start': 20,
        'end': 80,
        'step': 0.1,
    },
]

dye_in_col = 2      # dye of interest in column No. dye_in_col on 'Multicomponent Data' sheet
data_offset = 7     # rows to skip before first data in column No. dye_in_col
###############################################################################################



def select_int(limit: int) -> int:
    while True:
        user_input = input(f'Selection (0 - {limit}): ')
        try:
            number = int(user_input)
            if number <= limit and number >= 0:
                return number
            else:
                print(f'Select number from 0 to {limit}.')
        except ValueError:
            print('Select No.')

def print_numerated_list(list: list) -> None:
    for fileNo, file in enumerate(list):
            print(f'({fileNo})\t{file}')

def select_xls() -> Path | list:
    """ Returns Path of selected file if success and empty list if no files """
    filesInCWD = []
    for file in Path.cwd().glob('*.xls'):
        filesInCWD.append(file.name)
    
    if len(filesInCWD) != 0:
        print('Select .xls file in CWD to extract:')

        print_numerated_list(filesInCWD)

        return filesInCWD[select_int(len(filesInCWD) - 1)]        
    else:
        print('No .xls files in CWD. Add files and restart script.')
        return filesInCWD



###############################################################################################
file = select_xls()
if type(file) == list:
    print('Script stopped')
    sys.exit()
else:
    file_path = Path.cwd() / file

print('Select names for sheets (plate columns): ')
print_numerated_list(common_sheets)
sheet_names = common_sheets[select_int(len(common_sheets) - 1)]

print('Select names for columns (plate rows): ')
print_numerated_list(common_cols)
col_names = common_cols[select_int(len(common_cols) - 1)]

print('Select temperature axis: ')
print_numerated_list(common_temperatures)
temperature = common_temperatures[select_int(len(common_temperatures) - 1)]
col_T = np.arange(
    temperature['start'], 
    temperature['end'] + temperature['step'], 
    temperature['step']
)

output_name = input('Enter name of output file: ')

excel_data = pd.read_excel(
    file_path, 
    sheet_name = 'Multicomponent Data'
)
multicolumn = excel_data.iloc[:, dye_in_col].tolist()[data_offset:]

with pd.ExcelWriter(output_name + '.xlsx') as writer:
    for s_i, s in enumerate(sheet_names):
        n_of_empty_cols: int = 0
        for c_i, c in enumerate(col_names):
            # check if col is not empty
            if math.isnan(multicolumn[12*c_i + s_i]):
                n_of_empty_cols += 1
                continue

            # find signal in multicolumn
            signal = []
            for i, T in enumerate(col_T):
                try:
                    signal.append(multicolumn[96*i + 12*c_i + s_i])
                except:
                    print('Most likely the wrong \'data_offset\' was specified.\nCheck it and restart. Ignore output file, it is wrong.')
                    sys.exit()

            # add signal column
            pd.DataFrame({c: signal}).to_excel(
                writer, 
                sheet_name = s, 
                index = False, 
                startcol = c_i + 1,
            )
        
        # skip sheet if every col is empty
        if n_of_empty_cols == len(col_names):
            continue
        
        # add temperature column
        pd.DataFrame({'T': col_T}).to_excel(
            writer, 
            sheet_name = s, 
            index = False, 
            startcol = 0,
        )

print(f'Your {output_name}.xlsx is done.')



