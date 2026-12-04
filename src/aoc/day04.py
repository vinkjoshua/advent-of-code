from pathlib import Path

import pandas as pd

#####
# Convert each bar code to a dataframe of a certain sequence length and then find out whether the colomn has less than 2 unique 
# values so you know its right


def get_input(input_file: Path):
    lines = input_file.read_text().strip().split("\n")
    return lines


def get_input_part2(input_file: Path):
    lines = input_file.read_text().strip()
    return lines


def get_n_unique_characters(barcode: str):
    return len(''.join(set(barcode)).replace('?', ''))


def get_sets_df(barcode: str, sequence_length: int):
    sets = [barcode[x:x+sequence_length] for x in range(0,len(barcode),sequence_length)]
    sets_df = pd.DataFrame([list(s) for s in sets])
    return sets_df


def is_repeating_sequence(sets_df: pd.DataFrame, sequence_length: int):
    for i in range(sequence_length):
        unique_array = sets_df.iloc[:, i].dropna().unique() # get the column of the df and get the unique letters in that column
        unique_str = ''.join(x for x in unique_array).replace('?','') # remove the question mark 
        if len(unique_str) >= 2: # if bigger than two, then we need to try the next size or sequence number
            return False

    return True


def find_n_instructions(barcode: str):
    if get_n_unique_characters(barcode) <= 1:
        return 1

    for sequence_length in range(2, len(barcode)):
        sets_df = get_sets_df(barcode, sequence_length)
        if is_repeating_sequence(sets_df, sequence_length):
            return sequence_length

    return len(barcode)


def find_total_instructions(barcode_list: list):
    return sum(find_n_instructions(barcode) for barcode in barcode_list)


if __name__ == "__main__":
    input_file = Path(__file__).parents[2] / "inputs" / "day04.txt"
    barcode_list = get_input(input_file)

    # n_instruction = find_total_instructions(barcode_list)
    # print(n_instruction)

    lines_part2 = get_input_part2(input_file)
    barcode_part2 = ''.join([line.strip() for line in lines_part2])
    print(barcode_part2)
    print(find_n_instructions(barcode_part2))