"""Finite checks for Ma and Zhang, version 2, §§1–5 (doi:10.5281/zenodo.24657451).

The normal forms follow Mandal and Neetu, arXiv:2602.09073v1, pp. 2–3.
For the size-two split see Ascoli et al., arXiv:2210.00669v1, p. 17.
For the order-twelve reference counts see doi:10.5269/bspm.78446, pp. 6–7.
Run with Python 3.9 or later and assertions enabled.
"""
import itertools
import json
import math


def group_tables(parameter, twist):
    elements = [(exponent, coset) for coset in range(2)
                for exponent in range(2 * parameter)]
    positions = {element: index for index, element in enumerate(elements)}
    table = []
    for exponent, coset in elements:
        row = []
        for other_exponent, other_coset in elements:
            product = ((exponent + (-1 if coset else 1) * other_exponent
                        + twist * parameter * coset * other_coset) % (2 * parameter),
                       (coset + other_coset) % 2)
            row.append(positions[product])
        table.append(row)
    return checked_tables(table)


def checked_tables(table):
    order = len(table)
    universe = set(range(order))
    assert all(set(row) == universe for row in table)
    assert all({table[left][right] for left in range(order)} == universe
               for right in range(order))
    assert table[0] == list(range(order))
    assert all(table[element][0] == element for element in range(order))
    inverse = []
    for element in range(order):
        candidates = [other for other in range(order)
                      if table[element][other] == table[other][element] == 0]
        assert len(candidates) == 1
        inverse.append(candidates[0])
    for left, middle, right in itertools.product(range(order), repeat=3):
        assert table[table[left][middle]][right] == table[left][table[middle][right]]
    quotient = [[table[left][inverse[right]] for right in range(order)]
                for left in range(order)]
    return table, quotient


def count_subsets(tables, sizes):
    product, quotient = tables
    order = len(product)
    result = {}
    for size in sizes:
        counts = [0, 0, 0]
        for subset in itertools.combinations(range(order), size):
            products = {product[left][right] for left in subset for right in subset}
            quotients = {quotient[left][right] for left in subset for right in subset}
            category = 0 if len(products) > len(quotients) else (
                1 if len(products) < len(quotients) else 2)
            counts[category] += 1
        assert sum(counts) == math.comb(order, size)
        result[str(size)] = counts
    return result


def permutation_confirmation(parameter, table):
    modulus = 2 * parameter
    elements = [(exponent, coset) for coset in range(2) for exponent in range(modulus)]
    positions = {element: index for index, element in enumerate(elements)}
    generator_a = tuple(positions[((exponent + 1) % modulus, coset)]
                        for exponent, coset in elements)
    generator_b = tuple(positions[((-exponent + parameter * coset) % modulus, 1 - coset)]
                        for exponent, coset in elements)

    def compose(left, right):
        return tuple(left[right[index]] for index in range(len(elements)))

    identity = tuple(range(len(elements)))
    powers = [identity]
    for exponent in range(1, modulus):
        powers.append(compose(generator_a, powers[-1]))
    permutations = powers + [compose(power, generator_b) for power in powers]
    assert len(set(permutations)) == 4 * parameter
    assert compose(generator_a, powers[-1]) == identity
    assert compose(generator_b, generator_b) == powers[parameter]
    assert compose(generator_b, generator_a) == compose(powers[-1], generator_b)
    for left, right in itertools.product(range(len(elements)), repeat=2):
        assert compose(permutations[left], permutations[right]) == permutations[table[left][right]]


def dihedral_tables(rotation_order):
    elements = [(exponent, coset) for coset in range(2)
                for exponent in range(rotation_order)]
    positions = {element: index for index, element in enumerate(elements)}
    return checked_tables([
        [positions[((exponent + (-1 if coset else 1) * other_exponent)
                    % rotation_order, (coset + other_coset) % 2)]
         for other_exponent, other_coset in elements]
        for exponent, coset in elements
    ])


def parity(counts):
    return [value % 2 for value in counts]


def check_dihedral_reduction(parameter, counts):
    factor = 2 * (parameter & -parameter)
    odd_part = 2 * parameter // factor
    reduced = count_subsets(dihedral_tables(odd_part), range(2 * odd_part + 1))
    for size, triple in counts.items():
        actual_size = int(size)
        expected = [0, 0, 0] if actual_size % factor else parity(reduced[str(actual_size // factor)])
        assert parity(triple) == expected, (parameter, size, triple, expected)
    first = next(int(size) for size, triple in counts.items() if int(size) and any(parity(triple)))
    assert first == 2 * factor
    assert parity(counts[str(first)]) == [0, 0, 1]
    return {'odd_rotation_order': odd_part, 'size_divisor': factor, 'first_odd_size': first,
            'first_residue_triple': parity(counts[str(first)])}


def check_split_classification():
    gaps = {}
    for size in range(2, 11):
        parameter = 4 ** size
        modulus = 2 * parameter

        def product(left, right):
            exponent, coset = left
            other_exponent, other_coset = right
            if not coset:
                return ((exponent + other_exponent) % modulus, other_coset)
            if not other_coset:
                return ((exponent - other_exponent) % modulus, 1)
            return ((exponent - other_exponent + parameter) % modulus, 0)

        def inverse(element):
            exponent, coset = element
            return (((exponent + parameter) % modulus, 1) if coset else ((-exponent) % modulus, 0))

        by_split = []
        for rotations in range(size + 1):
            subset = [(4 ** index, int(index >= rotations)) for index in range(size)]
            products = {product(left, right) for left in subset for right in subset}
            quotients = {product(left, inverse(right)) for left in subset for right in subset}
            gap = len(products) - len(quotients)
            if rotations == size:
                expected = -(size - 1) * (size - 2) // 2
            else:
                expected = rotations * (3 - rotations) // 2
            assert gap == expected
            by_split.append(gap)
        gaps[str(size)] = by_split
    return gaps


def main():
    if not __debug__:
        raise RuntimeError("Enable Python assertions to check the identities.")
    dicyclic = {}
    quotient_congruences = {}
    iterated_congruences = {}
    for parameter in [2, 3, 4, 5, 6]:
        tables = group_tables(parameter, 1)
        permutation_confirmation(parameter, tables[0])
        last_size = 4 * parameter if parameter <= 4 else 4 * (parameter & -parameter)
        counts = count_subsets(tables, range(last_size + 1))
        if parameter <= 4:
            dicyclic[str(parameter)] = counts
        reduced = count_subsets(dihedral_tables(parameter), range(last_size // 2 + 1))
        for size in range(last_size + 1):
            expected = [0, 0, 0] if size % 2 else parity(reduced[str(size // 2)])
            assert parity(counts[str(size)]) == expected
        quotient_congruences[str(parameter)] = True
        iterated_congruences[str(parameter)] = check_dihedral_reduction(parameter, counts)
        if parameter in [2, 4]:
            assert all(all(value % 2 == 0 for value in counts[str(size)])
                       for size in range(1, 4 * parameter))
    assert dicyclic['3']['4'] == [126, 228, 141]
    assert 126 % 4 == 2 and 126 % 12 == 6
    cyclic_checks = {}
    for order, prime in [(8, 2), (9, 3)]:
        table = [[(left + right) % order for right in range(order)] for left in range(order)]
        counts = count_subsets(checked_tables(table), range(order + 1))
        assert all(all(value % prime == 0 for value in counts[str(size)])
                   for size in range(1, order))
        cyclic_checks[str(order)] = True
    witnesses = []
    for parameter in range(3, 513):
        if parameter & (parameter - 1) == 0:
            continue
        power = parameter & -parameter
        size = 4 * power
        assert 2 <= size <= 2 * parameter
        assert math.comb(4 * parameter, size) % 2 == 1
        witnesses.append([parameter, size])
    odd_dihedral_pairs = {}
    for rotation_order in range(1, 20, 2):
        actual = count_subsets(dihedral_tables(rotation_order), [2])['2']
        assert actual == [rotation_order * (rotation_order - 1), 0, rotation_order ** 2]
        odd_dihedral_pairs[str(rotation_order)] = actual
    output = {
        'comparison_order': ['S', 'D', 'B'],
        'dicyclic_all_sizes': dicyclic,
        'central_quotient_congruences': quotient_congruences,
        'iterated_dicyclic_congruences': iterated_congruences,
        'dicyclic_additional_sizes': {'5': [0, 4], '6': [0, 8]},
        'odd_dihedral_pair_counts': odd_dihedral_pairs,
        'fixed_size_comparison_gaps_by_rotation_count_base4_samples': check_split_classification(),
        'cyclic_prime_power_checks': cyclic_checks,
        'binomial_obstruction_range': [3, 512],
        'binomial_obstruction_cases': len(witnesses),
        'first_obstructions': witnesses[:10],
        'dicyclic_12_size_4': [126, 228, 141],
        'dicyclic_12_size_4_total': 495,
        'question_6_1_remainder_mod_4': 2,
        'question_6_2_remainder_mod_12': 6,
        'mathematical_scope': 'Exact finite enumeration of MSTD, MDTS and balanced subsets, binomial parity and selected comparison gaps. The general parity and fixed-size asymptotic statements have written proofs in note.tex.',
    }
    print(json.dumps(output, indent=2, sort_keys=True))


if __name__ == '__main__':
    main()
