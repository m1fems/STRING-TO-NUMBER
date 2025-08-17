def words_to_number(number_str):
    """
    Convert a string representation of a number into its numeric value.
    Supports numbers from 0 to 999,999,999,999 (up to billions).
    
    Examples:
        "one" -> 1
        "twenty-one" -> 21
        "one hundred twenty-three" -> 123
        "one million two hundred thirty-four thousand five hundred sixty-seven" -> 1,234,567
    """
    # Dictionary to map words to numbers
    word_to_num = {
        'zero': 0, 'one': 1, 'two': 2, 'three': 3, 'four': 4,
        'five': 5, 'six': 6, 'seven': 7, 'eight': 8, 'nine': 9,
        'ten': 10, 'eleven': 11, 'twelve': 12, 'thirteen': 13, 'fourteen': 14,
        'fifteen': 15, 'sixteen': 16, 'seventeen': 17, 'eighteen': 18, 'nineteen': 19,
        'twenty': 20, 'thirty': 30, 'forty': 40, 'fifty': 50, 'sixty': 60,
        'seventy': 70, 'eighty': 80, 'ninety': 90,
        'hundred': 100, 'thousand': 1000, 'million': 1000000, 'billion': 1000000000
    }
    
    # Handle hyphenated numbers (e.g., twenty-one -> twenty one)
    number_str = number_str.replace('-', ' ').lower()
    words = number_str.split()
    
    current = 0
    result = 0
    
    for word in words:
        if word in word_to_num:
            num = word_to_num[word]
            if num >= 100:  # hundred, thousand, million, billion
                if num == 100:
                    current *= num
                else:
                    current *= num
                    result += current
                    current = 0
            else:
                current += num
    
    return result + current

if __name__ == "__main__":
    # Test cases
    test_cases = [
        "five hundred twenty four million one hundred eighty three thousand two hundred ninety",

        "eight hundred seventy two million six hundred forty one thousand three hundred fifty one",

        "three hundred ninety one million eight hundred thirty five thousand seven hundred ten",

        "six hundred thirty two million four hundred seventy two thousand ninety seven",

        "one hundred twenty five million nine hundred fifty three thousand eight hundred twenty",

        "ninety three million four hundred twelve thousand six hundred sixty five",

        "seven hundred eleven million thirty nine thousand two hundred four",

        "two hundred sixty eight million five hundred ten thousand sixty eight",

        "eight million two hundred thirty five thousand one hundred twelve",

        "nine hundred ninety eight million seven hundred sixty one thousand forty nine"

    ]
    
    for test in test_cases:
        print(f'"{test}" -> {words_to_number(test):,d}')
