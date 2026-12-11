import pytest

from foam_io import read_function_object

HEADER = "# Solver information\n# Time\tp_solver\tp_initial\n"


def write(case, start, rows):
    folder = case / "postProcessing" / "solverInfo" / start
    folder.mkdir(parents=True)
    (folder / "solverInfo.dat").write_text(HEADER + rows)


def test_reads_columns_and_joins_restarts(tmp_path):
    write(tmp_path, "0", "1\tGAMG\t1.0\n2\tGAMG\t0.5\n")
    write(tmp_path, "1", "2\tGAMG\t0.4\n3\tGAMG\t0.2\n")
    data = read_function_object(tmp_path, "solverInfo")
    assert list(data.columns) == ["Time", "p_solver", "p_initial"]
    assert list(data["Time"]) == [1, 2, 3]
    assert list(data["p_initial"]) == [1.0, 0.4, 0.2]


def test_missing_output_raises(tmp_path):
    with pytest.raises(FileNotFoundError):
        read_function_object(tmp_path, "solverInfo")
