from seasons import convert_minutes_to_words

def test_seasons():
    assert convert_minutes_to_words(15266880) == "Fifteen million, two hundred sixty-six thousand, eight hundred eighty minutes"
    assert convert_minutes_to_words(12592800) == "Twelve million, five hundred ninety-two thousand, eight hundred minutes"
    assert convert_minutes_to_words(17370720) == "Seventeen million, three hundred seventy thousand, seven hundred twenty minutes"
    assert convert_minutes_to_words(29, 1, 2983) == "Invalid Date"


