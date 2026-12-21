from collections import Counter
from fractions import Fraction
from itertools import combinations
import json
from pathlib import Path


def words(length, count_b):
    for positions in combinations(range(length), count_b):
        yield ''.join('B' if index in positions else 'A' for index in range(length))


def rotation(word):
    return min(word[index:] + word[:index] for index in range(len(word)))


def require(condition, message):
    if not condition:
        raise ValueError(message)


def remainder(matrix, basis):
    v = [int(word == 'AABBAAA') - int(word == 'AABABAA') for word in basis]
    residual = [[Fraction(x - 1440*a*b) for x, b in zip(row, v)]
                for row, a in zip(matrix, v)]
    rank = 0
    for k in range(len(v)):
        row = residual[k]
        if row[k] == 0:
            require(not any(row), 'Nonzero row at zero pivot')
            continue
        require(row[k] > 0, 'Negative pivot')
        rank += 1
        residual = [[x - r[k]*y/row[k] for x, y in zip(r, row)] for r in residual]
    require(not any(map(any, residual)) and rank == 14, 'Residual matrix')
    print('I block after subtracting 1440 vv^T has 14 positive pivots and 7 zero rows')


def main():
    blocks = json.loads(Path(__file__).with_name('certificate.json').read_text())
    specifications = [('', 7, 2), ('A', 6, 2), ('B', 6, 1)]
    require(len(blocks) == len(specifications), 'Expected three Gram blocks')
    computed = Counter()
    for block, (weight, length, count_b) in zip(blocks, specifications):
        basis = list(words(length, count_b))
        size = len(basis)
        matrix = block['G']
        factor = block['F']
        diagonal = [Fraction(entry) for entry in block['d']]
        require(len(diagonal) == size and min(diagonal) >= 0, 'Invalid diagonal')
        for rows in (matrix, factor):
            require(len(rows) == size and all(len(row) == size for row in rows), 'Invalid matrix size')
            require(all(type(entry) is int for row in rows for entry in row), 'Expected integers')
        for row, left in enumerate(basis):
            for column, right in enumerate(basis):
                reconstructed = sum(pivot * lhs * rhs for pivot, lhs, rhs in
                                    zip(diagonal, factor[row], factor[column]))
                require(matrix[row][column] == reconstructed, f'Factorization entry {row},{column}')
                computed[rotation(left[::-1] + weight + right + weight)] += matrix[row][column]
        positive = sum(entry > 0 for entry in diagonal)
        print(f'{weight or "I"} block of size {size} has {positive} positive weights and exact factorization')
        if not weight:
            remainder(matrix, basis)
    multiplicities = Counter(map(rotation, words(14, 4)))
    comparator = rotation('AAABAAB' * 2)
    require((sum(multiplicities.values()), len(multiplicities), multiplicities[comparator]) ==
            (1001, 73, 7), 'Incorrect word counts')
    target = {word: 720 * (multiplicity - (1001 if word == comparator else 0))
              for word, multiplicity in multiplicities.items()}
    require(set(computed) == set(target), 'Incorrect cyclic support')
    require(all(computed[word] == coefficient for word, coefficient in target.items()),
            'Incorrect cyclic coefficient')
    print('The 1001 words give 73 matching cyclic coefficients and comparator multiplicity 7')


if __name__ == '__main__':
    main()
