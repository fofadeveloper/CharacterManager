class Character:
    """Represent a simple game character with basic attributes."""
    # نماینده یک شخصیت بازی با ویژگی های ساده

    def __init__(self, name, level, health):
        # سازنده کلاس: نام، سطح، سلامتی
        self.name = name
        self.level = level
        self.health = health

    def power(self):
        """Return a basic calculated power value."""
        # محاسبه قدرت شخصیت (سطح * سلامتی)
        return self.level * self.health

    def to_dict(self):
        """Return dictionary for JSON serialization."""
        # تبدیل شی به دیکشنری جهت ذخیره در JSON
        return {
            "name": self.name,
            "level": self.level,
            "health": self.health
        }
