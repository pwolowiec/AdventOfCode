from dataclasses import dataclass

from my_tools import *


@dataclass
class Parameter:
    value: int
    mode: int


class Intcode:
    def __init__(self, file_name):
        self.numbers = {i: int(n) for i, n in enumerate(get_lines(file_name)[0].split(','))}
        self.current_index = 0
        self.relative_base = 0
        self.no_of_parameters_for_opcode = {
            1: (2, 1),
            2: (2, 1),
            3: (0, 1),
            4: (1, 0),
            5: (2, 0),
            6: (2, 0),
            7: (2, 1),
            8: (2, 1),
            9: (1, 0),
            99: (0, 0),
        }

    def test(self, input_variable, expected_value):
        value = self.run(input_variable)
        if value != expected_value:
            print(f'Got {value}, expected {expected_value}')

    def run(self, input_variable):
        output_variables = []

        while True:
            # print(f'{self.current_index:5} {self.relative_base:5} {self.numbers}')

            opcode, input_values, output_index = self.get_next_instruction()

            if opcode == 1:
                self.set_number(output_index, input_values[0] + input_values[1])

            elif opcode == 2:
                self.set_number(output_index, input_values[0] * input_values[1])

            elif opcode == 3:
                self.set_number(output_index, input_variable)

            elif opcode == 4:
                output_variables.append(input_values[0])

            elif opcode == 5:
                if input_values[0] != 0:
                    self.current_index = input_values[1]

            elif opcode == 6:
                if input_values[0] == 0:
                    self.current_index = input_values[1]

            elif opcode == 7:
                self.set_number(output_index, int(input_values[0] < input_values[1]))

            elif opcode == 8:
                self.set_number(output_index, int(input_values[0] == input_values[1]))

            elif opcode == 9:
                self.relative_base += input_values[0]

            elif opcode == 99:
                return output_variables

    def get_next_instruction(self):
        opcode, input_parameters, output_parameters = self.get_next_instruction_and_parameters()

        input_values = list(map(self.convert_parameter_to_value, input_parameters))
        output_index = output_parameters[0] if len(output_parameters) > 0 else None

        return opcode, input_values, output_index

    def get_next_instruction_and_parameters(self):
        opcode, modes = self.get_instruction()

        no_of_input_parameters, no_of_output_parameters = self.no_of_parameters_for_opcode[opcode]
        input_modes, output_modes = modes[:no_of_input_parameters], modes[no_of_input_parameters:]

        self.current_index += 1
        input_parameters = self.load_parameters(input_modes, no_of_input_parameters)
        output_parameters = self.load_parameters(output_modes, no_of_output_parameters)

        return opcode, input_parameters, output_parameters

    def load_parameters(self, modes, no_of_parameters):
        parameters = [Parameter(self.get_number(self.current_index + i), modes[i]) for i in range(no_of_parameters)]
        self.current_index += no_of_parameters
        return parameters

    def get_instruction(self):
        number = self.get_number(self.current_index)
        opcode = number % 100
        modes = [(number // (100 * pow(10, i))) % 10 for i in range(0, 3)]
        return opcode, modes

    def convert_parameter_to_value(self, parameter):
        if parameter.mode == 0:
            return self.get_number(parameter.value)
        elif parameter.mode == 1:
            return parameter.value
        elif parameter.mode == 2:
            return self.get_number(self.relative_base + parameter.value)

    def set_number(self, index: Parameter, value):
        if index.mode == 0:
            self.numbers[index.value] = value
        elif index.mode == 2:
            self.numbers[self.relative_base + index.value] = value

    def get_number(self, index: int):
        if index in self.numbers:
            return self.numbers[index]
        return 0


def main():
    Intcode('example0.txt').test(5, [12410607])
    Intcode('example1.txt').test(1, [109, 1, 204, -1, 1001, 100, 1, 100, 1008, 100, 16, 101, 1006, 101, 0, 99])
    Intcode('example2.txt').test(1, [1219070632396864])
    Intcode('example3.txt').test(1, [1125899906842624])

    print(Intcode('input9.txt').run(1))


if __name__ == '__main__':
    print()
    main()
