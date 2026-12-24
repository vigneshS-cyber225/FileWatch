from filewatch import (
    hash_file,
    scan_folder,
    save_baseline,
    load_baseline,
    compare_snapshots
)


# Test 1: SHA-256 hashing
def test_hash_file(tmp_path):
    file = tmp_path / "sample.txt"
    file.write_text("Hello World")

    result = hash_file(file)

    assert result == (
        "a591a6d40bf420404a011733cfb7b190d"
        "62c65bf0bcda32b57b277d9ad9f146e"
    )


# Test 2: Added file detection
def test_added_file(tmp_path):
    old = scan_folder(tmp_path)

    file = tmp_path / "new.txt"
    file.write_text("New file")

    new = scan_folder(tmp_path)

    added, modified, deleted = compare_snapshots(old, new)

    assert added == ["new.txt"]
    assert modified == []
    assert deleted == []


# Test 3: Modified file detection
def test_modified_file(tmp_path):
    file = tmp_path / "sample.txt"
    file.write_text("Original content")

    old = scan_folder(tmp_path)

    file.write_text("Modified content")

    new = scan_folder(tmp_path)

    added, modified, deleted = compare_snapshots(old, new)

    assert added == []
    assert modified == ["sample.txt"]
    assert deleted == []


# Test 4: Deleted file detection
def test_deleted_file(tmp_path):
    file = tmp_path / "sample.txt"
    file.write_text("Delete this file")

    old = scan_folder(tmp_path)

    file.unlink()

    new = scan_folder(tmp_path)

    added, modified, deleted = compare_snapshots(old, new)

    assert added == []
    assert modified == []
    assert deleted == ["sample.txt"]


# Test 5: Unchanged folder
def test_no_changes(tmp_path):
    file = tmp_path / "sample.txt"
    file.write_text("No changes")

    old = scan_folder(tmp_path)
    new = scan_folder(tmp_path)

    added, modified, deleted = compare_snapshots(old, new)

    assert added == []
    assert modified == []
    assert deleted == []


# Test 6: Subfolder scanning
def test_subfolder(tmp_path):
    folder = tmp_path / "subfolder"
    folder.mkdir()

    file = folder / "sample.txt"
    file.write_text("Subfolder file")

    snapshot = scan_folder(tmp_path)

    assert "subfolder/sample.txt" in snapshot


# Test 7: Save and load JSON baseline
def test_baseline_json(tmp_path):
    folder = tmp_path / "files"
    folder.mkdir()

    file = folder / "sample.txt"
    file.write_text("Baseline test")

    baseline = tmp_path / "baseline.json"

    original = save_baseline(folder, baseline)
    loaded = load_baseline(baseline)

    assert baseline.exists()
    assert original == loaded