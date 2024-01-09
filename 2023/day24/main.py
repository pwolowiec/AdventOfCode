from Geometry3D import *

from my_tools import *


def main():
    # lines, lower, upper = get_lines('example.txt'), 7, 27
    lines, lower, upper = get_lines('input.txt'), 200000000000000, 400000000000000

    storms = get_storms(lines)

    print(part1(storms, lower, upper))
    print(part2(storms))


def get_storms(lines):
    storms = []
    for line in lines:
        p, v = line.split(' @ ')
        storms.append((Coords3.from_str(p), Coords3.from_str(v)))
    return storms


def part1(storms, lower, upper):
    total = 0
    for i, s1 in enumerate(storms):
        for s2 in storms[i + 1:]:
            p1 = Coords(s1[0].y, s1[0].x)
            v1 = Coords(s1[1].y, s1[1].x)
            p2 = Coords(s2[0].y, s2[0].x)
            v2 = Coords(s2[1].y, s2[1].x)
            intersect = get_intersect(p1, v1, p2, v2)

            time1 = get_time(p1, v1, intersect)
            time2 = get_time(p2, v2, intersect)

            if (lower <= intersect.x <= upper
                    and lower <= intersect.y <= upper
                    and time1 > 0
                    and time2 > 0):
                total += 1
    return total


def get_intersect(p1, v1, p2, v2):
    xdiff = (v1.x, v2.x)
    ydiff = (v1.y, v2.y)

    def det(a, b):
        return a[0] * b[1] - a[1] * b[0]

    div = det(xdiff, ydiff)
    if div == 0:
        return Coords(0, 0)

    d = (det(p1, p1 + v1), det(p2, p2 + v2))
    x = det(d, xdiff) / div
    y = det(d, ydiff) / div
    return Coords(y, x)


def get_time(p, v, intersect):
    return (intersect - p).x / v.x


def part2(storms):
    special_index, index_a, index_b = 0, 1, 3

    special_storm = storms[special_index]
    for i, storm in enumerate(storms):
        storms[i] = (storm[0] - special_storm[0], storm[1] - special_storm[1])

    set_sig_figures(2)

    origin_point = Point(*storms[special_index][0])
    point_a0 = Point(*storms[index_a][0])
    point_b0 = Point(*storms[index_b][0])
    point_a1 = Point(*(storms[index_a][0] + storms[index_a][1]))
    point_b1 = Point(*(storms[index_b][0] + storms[index_b][1]))
    line_a = Line(point_a0, point_a1)
    line_b = Line(point_b0, point_b1)
    plane_a = Plane(origin_point, point_a0, point_a1)
    plane_b = Plane(origin_point, point_b0, point_b1)

    line_ab = plane_a.intersection(plane_b)
    point_a = line_ab.intersection(line_a)
    point_b = line_ab.intersection(line_b)

    time_a = get_intersect_time(point_a, point_a0, point_a1)
    time_b = get_intersect_time(point_b, point_b0, point_b1)
    time_ab = time_b - time_a

    scaled_answer_velocity = Vector(point_a, point_b)
    answer_velocity = scaled_answer_velocity * (1 / time_ab)
    answer_origin = Point(point_a).move(answer_velocity * -time_a)

    answer = Point(answer_origin).move(Vector(*special_storm[0]))

    # print(origin_point)
    # print(point_a0, point_a1)
    # print(point_b0, point_b1)
    # print(plane_a)
    # print(plane_b)
    # print(line_ab)
    # print(point_a)
    # print(point_b)
    # print(time_a)
    # print(time_b)
    # print(answer_velocity)
    # print(answer_origin)
    # print(answer)

    return answer.x + answer.y + answer.z


def get_intersect_time(intersect_point, point0, point1):
    vector_unit_a = Vector(point0, point1)
    vector_a = Vector(point0, intersect_point)
    time_a = vector_a.length() / vector_unit_a.length()
    return time_a


if __name__ == '__main__':
    print()
    main()
