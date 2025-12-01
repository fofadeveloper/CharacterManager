from storage import save_characters, load_characters


def test_storage_system(tmp_path, monkeypatch):
    # ساخت فایل موقت به جای فایل اصلی
    temp_file = tmp_path / "temp.json"
    monkeypatch.setattr("storage.DATA_FILE", str(temp_file))

    sample = [{"name": "Test", "level": 1, "health": 100}]
    save_characters(sample)

    loaded = load_characters()
    assert loaded == sample
