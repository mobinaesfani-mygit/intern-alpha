import pytest

from matrix import (
    zeros,
    identity,
    transpose,
    add,
    scale,
    multiply,
    pretty,
)


# zeros

def test_zeros():
    assert zeros(2, 3) == [
        [0, 0, 0],
        [0, 0, 0],
    ]


def test_zeros_empty_dimensions():
    assert zeros(0, 3) == []
    assert zeros(2, 0) == [[], []]


# identity

def test_identity():
    assert identity(3) == [
        [1, 0, 0],
        [0, 1, 0],
        [0, 0, 1],
    ]


def test_identity_zero():
    assert identity(0) == []


# transpose

def test_transpose():
    assert transpose([[1, 2, 3], [4, 5, 6]]) == [
        [1, 4],
        [2, 5],
        [3, 6],
    ]


def test_transpose_empty():
    assert transpose([]) == []


def test_transpose_twice():
    matrix = [[1, 2], [3, 4]]
    assert transpose(transpose(matrix)) == matrix


# add

def test_add():
    assert add([[1, 2], [3, 4]], [[5, 6], [7, 8]]) == [
        [6, 8],
        [10, 12],
    ]


def test_add_shape_mismatch():
    with pytest.raises(ValueError):
        add([[1, 2]], [[1], [2]])


# scale

def test_scale():
    assert scale([[1, 2], [3, 4]], 2) == [
        [2.0, 4.0],
        [6.0, 8.0],
    ]


def test_scale_negative():
    assert scale([[1, -2]], -2) == [[-2.0, 4.0]]


# multiply

def test_multiply():
    assert multiply(
        [[1, 2, 3], [4, 5, 6]],
        [[7, 8], [9, 10], [11, 12]]
    ) == [
        [58, 64],
        [139, 154],
    ]


def test_multiply_identity():
    matrix = [[1, 2, 3], [4, 5, 6]]
    assert multiply(identity(2), matrix) == matrix


def test_multiply_shape_mismatch():
    with pytest.raises(ValueError):
        multiply([[1, 2]], [[1, 2]])


# pretty

def test_pretty():
    result = pretty([[1, 20], [300, 4]])

    assert result == (
        "1   20\n"
        "300 4"
    )


def test_pretty_empty():
    assert pretty([]) == ""


# input immutability

def test_functions_do_not_modify_input():
    matrix = [[1, 2], [3, 4]]
    original = [row[:] for row in matrix]

    transpose(matrix)
    scale(matrix, 2)
    add(matrix, matrix)
    multiply(matrix, identity(2))
    pretty(matrix)

    assert matrix == original