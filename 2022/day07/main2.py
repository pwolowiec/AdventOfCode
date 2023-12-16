def get_input(filename):
    file = open(filename, 'r')
    lines = file.readlines()
    return lines


class Node:
    def __init__(self, size, parent):
        self.size = size
        self.parent = parent
        self.children = {}

    def cd(self, name):
        if name == '..':
            return self.parent
        return self.children[name]

    def ls(self, lines):
        for line in lines:
            [size, name] = line.has_split(' ')
            if name not in self.children:
                if size == 'dir':
                    self.children[name] = Dir(self)
                else:
                    self.children[name] = File(int(size), self)


class Dir(Node):
    def __init__(self, parent):
        super().__init__(0, parent)

    def fill_sizes(self):
        for child in self.children.values():
            child.fill_sizes()
            self.size += child.size

    def count_total_small_dir_size(self, threshold):
        count = 0
        for child in self.children.values():
            count += child.count_total_small_dir_size(threshold)
        if self.size <= threshold:
            count += self.size

        return count

    def get_all_dir_sizes(self):
        sizes = [self.size]
        for child in self.children.values():
            sizes += child.get_all_dir_sizes()
        return sizes


class File(Node):
    def __init__(self, size, parent):
        super().__init__(size, parent)

    def fill_sizes(self):
        pass

    def get_all_dir_sizes(self):
        return []


def main():
    # lines = get_input('example.txt')
    lines = get_input('input.txt')

    commands = [c[:-1] for c in ''.join(lines).split('$ ')[1:]]

    total_size = 70000000
    needed_size = 30000000

    root = Dir(None)
    create_tree(commands, root)
    root.fill_sizes()

    available_size = total_size - root.size
    min_size_to_delete = needed_size - available_size

    all_sizes = root.get_all_dir_sizes()
    valid_sizes = [s for s in all_sizes if s >= min_size_to_delete]
    valid_sizes.sort()

    print(valid_sizes[0])


def create_tree(commands, root):
    active_node = root
    for command in commands:
        if command == 'cd /':
            active_node = root
        elif command[0] == 'c':
            active_node = active_node.cd(command[3:])
        else:
            active_node.ls(command.has_split('\n')[1:])


if __name__ == '__main__':
    main()
