import polars as pl


def get_input(input_path: str):
    data = pl.read_csv(input_path, has_header=False, new_columns=["value"])
    return data


def sort_array(array: pl.DataFrame):
    sorted_array = array["value"].value_counts(sort=True)

    return sorted_array


def get_multiplied_value(series: pl.Series):
    multiplied_value = series[0]["value"]*series[1]["value"]*series[2]["value"]
    return multiplied_value


def get_multiplied_value_least(series: pl.Series):
    multiplied_value = series[-1]["value"]*series[-2]["value"]*series[-3]["value"]
    return multiplied_value

if __name__ == "__main__":
    array = get_input("/home/joshuavink/projects/advent-of-code/inputs/day01.txt")
    sorted_array = sort_array(array)

    print(get_multiplied_value(sorted_array))
    print(get_multiplied_value_least(sorted_array))
