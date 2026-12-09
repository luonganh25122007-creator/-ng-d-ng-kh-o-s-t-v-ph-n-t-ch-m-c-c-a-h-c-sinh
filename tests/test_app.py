import csv
from pathlib import Path

import pytest

import app


PROJECT_ROOT = Path(__file__).resolve().parents[1]
SAMPLE_VALID_CSV = PROJECT_ROOT / "sample_data" / "sample_valid.csv"


def write_csv(path: Path, headers: list[str], rows: list[list[str]] | None = None) -> None:
    with path.open("w", encoding="utf-8-sig", newline="") as output:
        writer = csv.writer(output)
        writer.writerow(headers)
        writer.writerows(rows or [])


def test_load_valid_sample_data_preserves_strings_and_column_order(
    monkeypatch: pytest.MonkeyPatch,
) -> None:
    monkeypatch.setattr(app, "DATA_FILE", SAMPLE_VALID_CSV)

    data = app.load_data()

    assert data.columns.tolist() == app.DATA_COLUMNS
    assert len(data) == 1
    assert data.loc[0, "Họ tên hoặc mã số"] == "000123"
    assert data.loc[0, "Lớp"] == "NA"
    assert data.loc[0, "Tong_Diem"] == "45"
    assert data.loc[0, "Muc_do"] == app.classify_score(45)


@pytest.mark.parametrize("file_contents", [None, ""])
def test_load_missing_or_empty_file_returns_empty_schema(
    tmp_path: Path,
    monkeypatch: pytest.MonkeyPatch,
    file_contents: str | None,
) -> None:
    data_file = tmp_path / "empty.csv"
    if file_contents is not None:
        data_file.write_text(file_contents, encoding="utf-8")
    monkeypatch.setattr(app, "DATA_FILE", data_file)

    data = app.load_data()

    assert data.empty
    assert data.columns.tolist() == app.DATA_COLUMNS


def test_load_csv_with_missing_column_raises_value_error(
    tmp_path: Path,
    monkeypatch: pytest.MonkeyPatch,
) -> None:
    data_file = tmp_path / "missing-column.csv"
    write_csv(data_file, app.DATA_COLUMNS[:-1], [[""] * (len(app.DATA_COLUMNS) - 1)])
    monkeypatch.setattr(app, "DATA_FILE", data_file)

    with pytest.raises(ValueError, match="không khớp với biểu mẫu 15 câu hỏi"):
        app.load_data()


@pytest.mark.parametrize(
    ("malformation", "message"),
    [
        ("duplicate-header", "tên cột bị trùng lặp"),
        ("unterminated-quote", "không hợp lệ hoặc bị lỗi định dạng"),
        ("extra-fields", "không hợp lệ"),
    ],
)
def test_load_malformed_csv_raises_value_error(
    tmp_path: Path,
    monkeypatch: pytest.MonkeyPatch,
    malformation: str,
    message: str,
) -> None:
    data_file = tmp_path / "malformed.csv"
    if malformation == "duplicate-header":
        data_file.write_text("Tong_Diem,Tong_Diem\n45,45\n", encoding="utf-8")
    else:
        write_csv(data_file, app.DATA_COLUMNS)
        with data_file.open("a", encoding="utf-8", newline="") as output:
            if malformation == "unterminated-quote":
                output.write('"unterminated\n')
            else:
                output.write(
                    ",".join(["unexpected"] * (len(app.DATA_COLUMNS) + 1)) + "\n"
                )
    monkeypatch.setattr(app, "DATA_FILE", data_file)

    with pytest.raises(ValueError, match=message):
        app.load_data()


def test_load_csv_rejects_non_utf8_file(
    tmp_path: Path,
    monkeypatch: pytest.MonkeyPatch,
) -> None:
    data_file = tmp_path / "invalid-encoding.csv"
    data_file.write_bytes(b"\xff\xfe\xff")
    monkeypatch.setattr(app, "DATA_FILE", data_file)

    with pytest.raises(ValueError, match="UTF-8"):
        app.load_data()


def test_calculate_group_scores_sums_answers_per_group() -> None:
    answers = {
        question: score
        for question, score in zip(
            app.QUESTIONS,
            [1, 2, 3, 4, 5, 1, 2, 3, 4, 5, 1, 2, 3, 4, 5],
        )
    }

    assert app.calculate_group_scores(answers) == {
        "Diem_HocTap": 10,
        "Diem_KyVong": 11,
        "Diem_CamXuc": 12,
        "Diem_TheChat": 12,
    }


@pytest.mark.parametrize(
    ("score", "expected_level"),
    [
        (15, app.LEVELS[0][1]),
        (30, app.LEVELS[0][1]),
        (31, app.LEVELS[1][1]),
        (48, app.LEVELS[1][1]),
        (49, app.LEVELS[2][1]),
        (62, app.LEVELS[2][1]),
        (63, app.LEVELS[3][1]),
        (75, app.LEVELS[3][1]),
    ],
)
def test_classify_score_includes_each_level_boundary(
    score: int,
    expected_level: str,
) -> None:
    assert app.classify_score(score) == expected_level


@pytest.mark.parametrize("score", [14, 76, 0, -1])
def test_classify_score_rejects_out_of_range_scores(score: int) -> None:
    with pytest.raises(ValueError, match="15 đến 75"):
        app.classify_score(score)
