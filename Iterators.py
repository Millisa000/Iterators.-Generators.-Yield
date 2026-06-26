class FlatIterator:

    def __init__(self, list_of_list):
        self.list_of_list = list_of_list
        self.main_idx = 0
        self.sub_idx = 0

    def __iter__(self):
        self.main_idx = 0
        self.sub_idx = 0
        return self

    def __next__(self):
        while self.main_idx < len(self.list_of_list):
            current_list = self.list_of_list[self.main_idx]
            if self.sub_idx < len(current_list):
                item = current_list[self.sub_idx]
                self.sub_idx += 1
                return item

            else:
                self.main_idx += 1
                self.sub_idx = 0
        raise StopIteration



def test_1():

    list_of_lists_1 = [
        ['a', 'b', 'c'],
        ['d', 'e', 'f', 'h', False],
        [1, 2, None]
    ]

    for flat_iterator_item, check_item in zip(
            FlatIterator(list_of_lists_1),
            ['a', 'b', 'c', 'd', 'e', 'f', 'h', False, 1, 2, None]
    ):

        assert flat_iterator_item == check_item

    assert list(FlatIterator(list_of_lists_1)) == ['a', 'b', 'c', 'd', 'e', 'f', 'h', False, 1, 2, None]


if __name__ == '__main__':
    test_1()
