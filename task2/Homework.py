from Trie import Trie


class Homework(Trie):
    def __init__(self):
        super().__init__()

    def count_words_with_suffix(self, suffix):
        if not isinstance(suffix, str) or not suffix:
            raise TypeError(f"Illegal argument for countWordsWithSuffix: suffix = {suffix} must be a non-empty string")

        return sum(1 for key in self.keys() if key.endswith(suffix))

    def has_prefix(self, prefix):
        if not isinstance(prefix, str) or not prefix:
            raise TypeError(f"Illegal argument for hasPrefix: prefix = {prefix} must be a non-empty string")

        current = self.root

        for char in prefix:
            if char not in current.children:
                return False
            current = current.children[char]
        return True