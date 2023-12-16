from dataclasses import dataclass

from my_tools import *


class Intcode:
    @dataclass
    class Parameter:
        value: int
        mode: int

    def __init__(self, file_name):
        self.input_variable = None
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
        self.input_variable(input_variable)
        value = self.run()
        if value != expected_value:
            print(f'Got {value}, expected {expected_value}')

    def input_values(self, values):
        self.input_variables = values

    def run(self):
        output_variables = []

        while True:
            # print(f'{self.current_index:5} {self.relative_base:5} {self.numbers}')

            opcode, input_values, output_index = self.get_next_instruction()

            if opcode == 1:
                self.set_number(output_index, input_values[0] + input_values[1])

            elif opcode == 2:
                self.set_number(output_index, input_values[0] * input_values[1])

            elif opcode == 3:
                while len(self.input_variables) == 0:
                    yield output_variables, False
                output_variables = []

                input_variable = self.input_variables.pop(0)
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
                yield output_variables, True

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
        parameters = [Intcode.Parameter(self.get_number(self.current_index + i), modes[i]) for i in
                      range(no_of_parameters)]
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
