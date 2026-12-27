"""Exact finite checks for Werner parity readout, using the standard library."""

from fractions import Fraction
from itertools import product


BELL_NUMERATORS = (
    ((1, 0), (0, 1)),     # Phi+
    ((1, 0), (0, -1)),    # Phi-
    ((0, 1), (1, 0)),     # Psi+
    ((0, 1), (-1, 0)),    # Psi-
)


def bell_outcomes(first, second):
    """Return the early/late joint outcome law on two Bell eigenstates."""
    first_pair = BELL_NUMERATORS[first]
    second_pair = BELL_NUMERATORS[second]
    probabilities = {}
    for early, late in product(range(4), repeat=2):
        early_readout = BELL_NUMERATORS[early]
        late_readout = BELL_NUMERATORS[late]
        numerator = sum(
            first_pair[a1][b1]
            * second_pair[a2][b2]
            * early_readout[a1][a2]
            * late_readout[b1][b2]
            for a1, a2, b1, b2 in product(range(2), repeat=4)
        )
        # The four Bell factors in the overlap each contribute 1/sqrt(2).
        probabilities[early, late] = Fraction(numerator, 4) ** 2
    return probabilities


def check_bell_protocol():
    """Recompute the Bell match rule from the circuit's basis amplitudes."""
    match = {}
    for first, second in product(range(4), repeat=2):
        law = bell_outcomes(first, second)
        for early in range(4):
            assert sum(law[early, late] for late in range(4)) == Fraction(1, 4)
        match[first, second] = sum(law[label, label] for label in range(4))
        assert match[first, second] == int(first == second)

    symmetric = range(3)
    antisymmetric = (3,)
    sectors = {"+": symmetric, "-": antisymmetric}
    results = {}
    for first_sector, second_sector in product(sectors, repeat=2):
        first_labels = sectors[first_sector]
        second_labels = sectors[second_sector]
        results[first_sector, second_sector] = sum(
            match[a, b] for a, b in product(first_labels, second_labels)
        ) / (len(first_labels) * len(second_labels))

    assert results == {
        ("+", "+"): Fraction(1, 3),
        ("+", "-"): 0,
        ("-", "+"): 0,
        ("-", "-"): 1,
    }
    return results


def basis_match_law(dimension, sector):
    """Probability of each single-pair match bit in a common basis."""
    equal = Fraction(2, dimension + 1) if sector == "+" else Fraction(0)
    return {True: equal, False: 1 - equal}


def pairwise_bias(dimension, even_weight):
    """Allow any late decision on the two commuting conditional states."""
    plus = basis_match_law(dimension, "+")
    minus = basis_match_law(dimension, "-")
    differences = []
    for first_equal, second_equal in product((False, True), repeat=2):
        even = (
            even_weight * plus[first_equal] * plus[second_equal]
            + (1 - even_weight) * minus[first_equal] * minus[second_equal]
        )
        odd = (
            plus[first_equal] * minus[second_equal]
            + minus[first_equal] * plus[second_equal]
        ) / 2
        differences.append(even - odd)
    assert sum(differences) == 0
    return sum(max(0, difference) for difference in differences)


def check_qubit_prior(match):
    """Check the Bell, pairwise, and convexity certificate formulas."""
    transition = Fraction(9, 10)

    def bell_bias(weight):
        return (
            weight * match["+", "+"]
            + (1 - weight) * match["-", "-"]
            - (match["+", "-"] + match["-", "+"]) / 2
        )

    assert bell_bias(Fraction(0)) == 1
    assert bell_bias(transition) == Fraction(2, 5)
    assert pairwise_bias(2, transition) == Fraction(2, 5)
    assert pairwise_bias(2, Fraction(1)) == Fraction(4, 9)

    # At the transition the even sector ranks are 9 and 1 and the odd
    # sector ranks are 3 and 3. Both mixtures are uniform on their support.
    assert transition / 9 == (1 - transition) / 1 == Fraction(1, 10)
    assert Fraction(1, 2) / 3 == Fraction(1, 6)

    # At w=1 the twirled effect bias is 2(b+c). Combine
    # -a+c <= 0, -a+2b-c <= 0, and a+4b+4c <= 1.
    w_one_certificate = (
        (Fraction(3, 4), (-1, 0, 1)),
        (Fraction(1, 4), (-1, 2, -1)),
        (Fraction(1), (1, 4, 4)),
    )
    assert combine_rows(w_one_certificate) == (0, Fraction(9, 2), Fraction(9, 2))

    for index in range(101):
        weight = Fraction(index, 100)
        pairwise = pairwise_bias(2, weight)
        assert pairwise == max((6 - 4 * weight) / 9, 4 * weight / 9)
        assert bell_bias(weight) == 1 - 2 * weight / 3
        assert (bell_bias(weight) > pairwise) == (weight < transition)

        # Interpolate the PPT upper bounds at 0, 9/10, and 1.
        if weight <= transition:
            fraction = weight / transition
            upper = (1 - fraction) + fraction * Fraction(2, 5)
        else:
            fraction = (weight - transition) / (1 - transition)
            upper = (1 - fraction) * Fraction(2, 5) + fraction * Fraction(4, 9)
        assert upper == max(bell_bias(weight), pairwise)

    assert success(bell_bias(Fraction(1, 2))) == Fraction(5, 6)
    assert success(pairwise_bias(2, Fraction(1, 2))) == Fraction(13, 18)


def success(bias):
    return (1 + bias) / 2


def combine_rows(rows):
    """Take a positive combination of three-variable linear inequalities."""
    assert all(weight > 0 for weight, _ in rows)
    return tuple(
        sum(weight * coefficients[index] for weight, coefficients in rows)
        for index in range(3)
    )


def effect_value(coefficients, first_swap, second_swap):
    identity, one_swap, both_swaps = coefficients
    return identity + one_swap * (first_swap + second_swap) + (
        both_swaps * first_swap * second_swap
    )


def effect_moments(dimension, coefficients):
    """Traces against I, F1, F2 and F1F2, using both sector dimensions."""
    dimensions = {
        sign: dimension * (dimension + sign) // 2 for sign in (-1, 1)
    }
    moments = [Fraction(0)] * 4
    for first, second in product(dimensions, repeat=2):
        contribution = (
            dimensions[first]
            * dimensions[second]
            * effect_value(coefficients, first, second)
        )
        for index, factor in enumerate((1, first, second, first * second)):
            moments[index] += contribution * factor
    return tuple(moments)


def check_fair_ppt(dimension):
    """Check weak duality and saturation for the fair-label PPT optimum."""
    d = dimension
    rows = (
        (Fraction(2 * (d + 1), d + 2), (-1, -d, 0)),
        (Fraction(1), (1, 2 * d, d * d)),
        (Fraction(d, d + 2), (1, -2, 1)),
    )
    combined = combine_rows(rows)
    assert combined[:2] == (0, 0)
    bound = (rows[1][0] + rows[2][0]) / combined[2]
    assert bound == Fraction(2, d * (d + 1))

    a = Fraction(d - 1, d + 1)
    effect = (a, -a / d, bound)
    for first, second in product((-1, 1), repeat=2):
        assert 0 <= effect_value(effect, first, second) <= 1
    for first, second in product((0, d), repeat=2):
        assert 0 <= effect_value(effect, first, second) <= 1

    assert effect_value(effect, -1, -1) == 1
    assert effect_value(effect, d, 0) == effect_value(effect, 0, d) == 0
    assert effect_value(effect, d, d) == 1

    fair_bias = (
        effect_value(effect, 1, 1) + effect_value(effect, -1, -1)
    ) / 2 - effect_value(effect, 1, -1)
    assert fair_bias == Fraction(4, d * (d + 1))
    assert pairwise_bias(d, Fraction(1, 2)) == Fraction(4, (d + 1) ** 2)
    return effect


def swap_moments(amplitudes):
    """Compute product-vector expectations from permutation matrix entries."""
    norm_squared = sum(value**2 for value in amplitudes.values())
    assert norm_squared == 1
    first = second = both = Fraction(0)
    for (a1, a2, b1, b2), value in amplitudes.items():
        first += value * amplitudes.get((b1, a2, a1, b2), 0)
        second += value * amplitudes.get((a1, b2, b1, a2), 0)
        both += value * amplitudes.get((b1, b2, a1, a2), 0)
    return (1, first, second, both)


def check_separable_witness(dimension, effect):
    """Compare each twirled product decomposition to its target effect."""
    d = dimension
    phi_phi = {(i, i, j, j): Fraction(1, d) for i, j in product(range(d), repeat=2)}
    disjoint = {(0, 0, 1, 1): Fraction(1)}
    half_match = {(0, 0, 0, 1): Fraction(1)}
    phi_moments = swap_moments(phi_phi)
    disjoint_moments = swap_moments(disjoint)
    _, half_first, half_second, half_both = swap_moments(half_match)
    average = (half_first + half_second) / 2
    half_moments = (1, average, average, half_both)

    moments = effect_moments(d, effect)
    trace = moments[0]
    assert d * d <= trace < d**4
    assert tuple(
        d * d * entangled + (trace - d * d) * separate
        for entangled, separate in zip(phi_moments, disjoint_moments)
    ) == moments
    complement = (1 - effect[0], -effect[1], -effect[2])
    assert tuple((d**4 - trace) * moment for moment in half_moments) == (
        effect_moments(d, complement)
    )

    # Test the last zero-memory obstruction with a product basis vector
    # orthogonal to the maximally entangled early vector.
    # Each nonzero amplitude is 1/sqrt(d), so every product costs 1/d.
    early_phi_late_01 = {(i, i, 0, 1): 1 for i in range(d)}
    first = sum((0, a2, a1, 1) in early_phi_late_01 for a1, a2, _, _ in early_phi_late_01)
    second = sum((a1, 1, 0, a2) in early_phi_late_01 for a1, a2, _, _ in early_phi_late_01)
    both = sum((0, 1, a1, a2) in early_phi_late_01 for a1, a2, _, _ in early_phi_late_01)
    antisymmetric_weight = (1 - Fraction(first + second - both, d)) / 4
    assert antisymmetric_weight == (1 - Fraction(2, d)) / 4
    assert (antisymmetric_weight > 0) == (d >= 3)


def check_qutrit_rank_two():
    """Check the spectral threshold and optimizer in the rank-two family."""
    small_weight_radical = -Fraction(1, 8)
    large_weight_radical = -small_weight_radical
    # The two weights are 1/2 + coefficient * sqrt(6).
    product_at_optimum = Fraction(1, 4) + 6 * (
        small_weight_radical * large_weight_radical
    )
    assert product_at_optimum == Fraction(5, 32)
    assert 4 - 72 * product_at_optimum < 0
    assert 9 + 288 * product_at_optimum == 3**2 * 6
    assert 6 * large_weight_radical**2 > Fraction(1, 6) ** 2

    # In the middle region, the rank-two norm is
    # 5 + 6*sqrt(1-4r) + sqrt(9+288r), with r the product of the weights.
    # Equality in Cauchy-Schwarz requires the second comparison vector
    # to be sqrt(2) times its first component.
    first_corner_squared = 1 - 4 * product_at_optimum
    second_corner_squared = (9 + 288 * product_at_optimum) / 72
    assert first_corner_squared + second_corner_squared == Fraction(9, 8)
    assert second_corner_squared == 2 * first_corner_squared
    norm_radical = 12 * large_weight_radical + 3
    assert 6 * norm_radical**2 == 108 * Fraction(9, 8)
    assert Fraction(5, 64) == Fraction(10, 128)
    assert norm_radical / 64 == Fraction(9, 128)
    assert 6 * norm_radical**2 > 11**2  # The product norm is 16.

    # If the smaller Schmidt weight s is at most 1/3 and the
    # active 2x2 block is indefinite, beating the product norm 16 requires
    # sqrt(9+288s(1-s)) > 5+12s. Check the factored squared difference.
    for index in range(101):
        small = Fraction(index, 300)
        product_weights = small * (1 - small)
        squared_difference = (
            9 + 288 * product_weights - (5 + 12 * small) ** 2
        )
        assert squared_difference == -432 * (
            small - Fraction(1, 6)
        ) * (small - Fraction(2, 9))
        if Fraction(1, 18) <= product_weights:
            assert (squared_difference > 0) == (
                Fraction(1, 6) < small < Fraction(2, 9)
            )


def sector_ranks(dimension):
    return tuple(dimension * (dimension + sign) // 2 for sign in (1, -1))


def compressed_sector_bias(dimension, memory_rank):
    """Bias from the projected SWAP decision with a rank-m retained register."""
    plus_inside = Fraction(memory_rank + 1, dimension + 1)
    minus_inside = Fraction(memory_rank - 1, dimension - 1)
    differences = (plus_inside, -minus_inside, minus_inside - plus_inside)
    assert sum(differences) == 0
    return sum(max(0, difference) for difference in differences)


def check_memory_benchmarks(dimension):
    """Verify the rank-two carry performance and historical-prior reduction."""
    d = dimension
    rank_two_bias = compressed_sector_bias(d, 2) * compressed_sector_bias(d, 1)
    assert rank_two_bias == Fraction(6, (d + 1) ** 2)
    assert (rank_two_bias > Fraction(4, d * (d + 1))) == (d >= 3)

    plus_rank, minus_rank = sector_ranks(d)
    combined_plus, combined_minus = sector_ranks(d * d)
    assert plus_rank**2 + minus_rank**2 == combined_plus
    assert 2 * plus_rank * minus_rank == combined_minus
    assert Fraction(plus_rank**2, combined_plus) == Fraction(
        (d + 1) ** 2, 2 * (d * d + 1)
    )
    for memory_rank in (1, 2, d, d * d):
        assert compressed_sector_bias(d * d, memory_rank) == Fraction(
            memory_rank + 1, d * d + 1
        )


def check_higher_dimensional_certificates(dimension):
    """Check the determinant and reference spectra in the all-d bound."""
    d = dimension
    k = d * (d - 2)
    constant = 1 + k
    linear = k * (4 + 3 * k) - d**4
    quadratic = 3 * k**2 + d**4
    if d == 4:
        assert 4 * constant * quadratic > linear**2
    else:
        assert min(constant, linear, quadratic) >= 0
    for index in range(11):
        tail = Fraction(index, 10 * d)
        determinant = (1 + k + k * tail) * (1 + 3 * k * tail) - (
            d**4 * tail * (1 - tail)
        )
        assert determinant == constant + linear * tail + quadratic * tail**2
        assert determinant > 0

    references = (
        (Fraction(7, 16),) * 2 + (Fraction(1, 8 * (d - 2)),) * (d - 2),
        (Fraction(5, 8),) + (Fraction(3, 8 * (d - 1)),) * (d - 1),
    )
    for spectrum in references:
        assert sum(spectrum) == 1
        assert sum(d * d * p / (d * d - 3 + 2 * d * p) for p in spectrum) <= 1



def check_spectrum(matrix, eigenvalues):
    """Use Newton identities through the matrix dimension, with integer entries."""
    size = len(matrix)
    assert len(eigenvalues) == size
    power = [[int(i == j) for j in range(size)] for i in range(size)]
    for exponent in range(1, size + 1):
        power = multiply(power, matrix)
        assert sum(power[i][i] for i in range(size)) == sum(x**exponent for x in eigenvalues)


def multiply(left, right):
    columns = list(zip(*right))
    return [[sum(x*y for x, y in zip(row, col)) for col in columns] for row in left]


def check_noisy_qutrit(signal):
    """Recover joint eigenspaces of the two integer matrices before Helstrom testing."""
    partial = [[signal[i][j] + signal[i+9][j+9] for j in range(9)] for i in range(9)]
    replacement = [
        [partial[i % 9][j % 9] if i // 9 == j // 9 else 0 for j in range(18)]
        for i in range(18)
    ]
    assert multiply(signal, replacement) == multiply(replacement, signal)
    pairs = ([(-16, 13)] + [(-4, -8)]*2 + [(-4, -5)]*3 + [(-4, -2)]*4
             + [(-1, -2)]*2 + [(2, -5)] + [(5, -2)]*2 + [(14, 13)]*3)
    gs, rs = (set(xs) for xs in zip(*pairs))
    assert len({100*g + r for g in gs for r in rs}) == len(gs)*len(rs)
    check_spectrum(replacement, [r for g, r in pairs])
    combined = [
        [100*g + r for g, r in zip(row_g, row_r)]
        for row_g, row_r in zip(signal, replacement)
    ]
    check_spectrum(combined, [100*g + r for g, r in pairs])
    # The joint eigenvalues determine a piecewise affine curve. Check every knot.
    knots = {Fraction(0), Fraction(1)}
    for g, r in pairs:
        if r != 2*g:
            point = Fraction(r, r-2*g)
            if 0 < point < 1:
                knots.add(point)
    assert knots == {0, Fraction(1, 6), Fraction(13, 45), Fraction(5, 9), 1}

    def bias(lam):
        return sum(max(0, 2*lam*g+(1-lam)*r) for g, r in pairs) / 256

    for lam in knots:
        assert bias(lam)*256 == (
            3*(13+15*lam) + max(0, 9*lam-5) + max(0, 13-45*lam) + 4*max(0, 6*lam-1)
        )
    assert bias(Fraction(1)) == Fraction(27, 64)
    assert bias(Fraction(2, 5)) == Fraction(313, 1280)
    assert bias(Fraction(9, 20)) == Fraction(1321, 5120)
    # Compare with the classical bias by squaring only positive operands.
    def above_classical(lam):
        excess = 128*bias(lam) - 10
        return excess > 0 and excess**2 > 81*6
    assert not above_classical(Fraction(421606, 1000000))
    assert above_classical(Fraction(421607, 1000000))


def check_channel_boundary():
    """Sum the measure/prepare channel on all four matrix units using 2P integer rays."""
    rays = [
        ((2, 0), (0, 0)), ((0, 0), (0, 2)),
        ((1, 1), (1, 1)), ((1, -1), (-1, 1)),
        ((1, -1j), (1j, 1)), ((1, 1j), (-1j, 1)),
    ]
    for i, j, a, b in product(range(2), repeat=4):
        # Twelve times the channel entry. Gaussian integers here have modulus <= 24.
        entry = sum(ray[j][i]*ray[a][b] for ray in rays)
        assert entry == 4*(a == i and b == j) + 4*(i == j and a == b)


def check_noisy_product():
    """A fixed crossing, the local drift there, and the estimates in the converse."""
    def product_bias(d, lam):
        assert lam >= Fraction(1, 3)
        first = 3*(d*(1+lam)-2)/4
        return first * Fraction(2, d*d-1) * Fraction(2, d+1)

    assert product_bias(4, Fraction(1, 3)) == Fraction(2, 15)
    assert product_bias(4, Fraction(1, 2)) == Fraction(4, 25)
    assert product_bias(4, Fraction(2, 3)) == Fraction(14, 75)
    # d=4, a=00, b=10 at lambda=1/2. Compression gives
    # C=4 |1><0| tensor diag(3,-1,-1,-1), with opposite signs in each transition.
    d = 4
    r_plus, r_minus = Fraction(3, 4), Fraction(1, 4)
    drift = 0
    recovery = 0
    for i, j in product(range(d), repeat=2):
        y = d*int(j == 0)-1
        initial = (d*int(i == 0)-1)*y
        alternate = (d*int(i == 1)-1)*y
        if initial > 0:
            drift += alternate-initial
        if i == 0:
            final = -y
            assert initial * final < 0
            recovery += Fraction((d*y)**2, 4)/(r_plus*abs(final)+r_minus*abs(initial))
    assert (drift, recovery) == (-24, 16)
    assert (drift+recovery)*Fraction(2, (d*d-1)**2) == Fraction(-16, 225)

    for d in [*range(4, 300), 1000, 10**6]:
        crossing = Fraction(d+2, 3*d)
        assert crossing <= Fraction(1, 2)
        assert product_bias(d, crossing) == Fraction(4, (d+1)**2)
        if d >= 128:
            assert Fraction(d, 18)-3 >= Fraction(d, 32)
            assert 4*d*d*(d-1) <= 5*d*(2+d*(d-2))
            assert 2*d*(d-2)-5*d >= d*d
            assert Fraction(6, 256*d) <= Fraction(1, 64**2)
            assert 1-Fraction(33**2, 2*32**2) > Fraction(65, 100)**2
            assert Fraction(65*31, 100*32)-Fraction(3, 2)*(1+Fraction(2, d-2))/64 > Fraction(1, 2)
            assert 3*(2+3072*d) < 10000*d


def check_qutrit_two_level():
    """Verify the joint carry spectrum, Weyl completion, and witness constants."""
    early = ((0, 1), (0, 2))
    late = tuple(product(range(3), repeat=2))
    seed = [
        {(pair, query): 1, (pair[::-1], query): -1}
        for pair in early
        for query in late
    ]

    def image(preparation):
        (a, b), (c, d) = preparation
        return (
            (preparation, 1),
            (((c, b), (a, d)), -3),
            (((a, d), (c, b)), -3),
            (((c, d), (a, b)), 9),
        )

    # Each integer seed row has a factor 1/2. This is four times the compression.
    signal = [
        [
            sum(
                left.get(output, 0) * coefficient * sign
                for state, sign in right.items()
                for output, coefficient in image(state)
            )
            for right in seed
        ]
        for left in seed
    ]
    eigenvalues = [-16] + [-4] * 9 + [-1] * 2 + [2] + [5] * 2 + [14] * 3
    check_spectrum(signal, eigenvalues)
    check_noisy_qutrit(signal)

    # Phase characters kill off-diagonals. Shifts average all diagonal entries.
    digits = range(3)
    for first, second in product(late, repeat=2):
        residues = [
            sum(p * (x - y) for p, x, y in zip(phases, first, second)) % 3
            for phases in product(digits, repeat=2)
        ]
        assert [residues.count(r) for r in digits] == ([9, 0, 0] if first == second else [3] * 3)
    for x, y in late:
        assert sorted(((x + a) % 3, (y + b) % 3) for a, b in late) == list(late)
    norm = Fraction(sum(abs(x) for x in eigenvalues), 4)
    assert norm / 64 == Fraction(27, 64)
    assert Fraction(3, 4) * Fraction(1, 2) == Fraction(3, 8)

    # Partial traces of the two swaps cancel the single-pair trace terms.
    fixed, traced = ((3, 1), (1, 0)), ((0, 0), (0, 1))
    coefficients = (1, -2, -2, 3)
    moment_coefficients = []
    for left, right in product((fixed, traced), repeat=2):
        moment_coefficients.append(sum(
            coefficients[i] * coefficients[j] * left[i // 2][j // 2] * right[i % 2][j % 2]
            for i, j in product(range(4), repeat=2)
        ))
    assert moment_coefficients == [-1, 0, 0, 9]
    square = Fraction(17, 64) - Fraction(1, 32)
    first = Fraction(1, 8)
    mass = Fraction(17, 2)
    shifted_first = first + mass / 8
    shifted_square = square + first / 4 + mass / 64
    cutoff = shifted_first**2 / shifted_square
    assert (shifted_first, shifted_square, cutoff) == (
        Fraction(19, 16), Fraction(51, 128), Fraction(361, 102)
    )
    assert 3 * shifted_square > shifted_first
    assert Fraction(27, 128) - cutoff / 16 + 3 * shifted_first / 8 == Fraction(355, 816)


def check_carry_signal():
    """Compare a direct two-swap compression with the carry and marginal formula."""
    # Keep unnormalized rows and multiply by twice the retention denominator.
    # These Gaussian-integer operations are exact in complex double precision.
    for d in (2, 3, 4):
        slots = list(product(range(d), repeat=2))
        labels = list(product(range(2), range(d), range(d)))
        x = {(i, a, b): (a + 2*b + 3*i) % 4 - 1 + 1j*((2*a + b*i) % 3 - 1)
             for i, a, b in labels}
        direct = {}
        for i, a, b in labels:
            for j, c, e in labels:
                # Apply I - d F1 - d F2 + d² F1 F2 to input with late slots (c,e).
                value = 0
                for u, v in slots:
                    amp = x[j, u, v]
                    images = ((u, v, c, e, 1), (c, v, u, e, -d),
                              (u, e, c, v, -d), (c, e, u, v, d*d))
                    for s, w, y, z, weight in images:
                        if (y, z) == (a, b):
                            value += weight*x[i, s, w].conjugate()*amp
                direct[i, a, b, j, c, e] = value

        for num, den in ((1, 3), (2, 5), (19, 20), (1, 1)):
            m = {}
            for i, a, b in labels:
                for j, c, e in labels:
                    rho = sum(x[k, a, b]*x[k, c, e].conjugate() for k in range(2))
                    outer = x[i, a, b]*x[j, c, e].conjugate()
                    m[i, a, b, j, c, e] = (num+den)*(i == j)*rho - 2*num*outer

            wrong_basis_detected = False
            for i, a, b in labels:
                for j, c, e in labels:
                    # Rotate the depolarized, compressed signal by iY.
                    flip = (-1)**(i+j)*direct[1-i, a, b, 1-j, c, e]
                    trace = sum(direct[k, a, b, k, c, e] for k in range(2))
                    actual = 2*num*flip + (den-num)*(i == j)*trace
                    mu = (b == e)*sum(m[i, a, k, j, c, k] for k in range(d))
                    mv = (a == c)*sum(m[i, k, b, j, k, e] for k in range(d))
                    r = (a == c and b == e)*sum(m[i, u, v, j, u, v] for u, v in slots)
                    expected = d*d*m[i, a, b, j, c, e] - d*(mu+mv) + r
                    assert actual == expected
                    if flip != direct[i, a, b, j, c, e]:
                        wrong_basis_detected = True
            assert wrong_basis_detected


def check_crossover():
    """Check the four-phase extraction, kernel, support cost and score conversion."""
    phases = (1, 1j, -1, -1j)
    # Components in carry-row order 0a, 0b, 1a, 1b. Row amplitudes are 4 and 3.
    vectors = [(4, 3*z, 4*z, 3*z*z) for z in phases]
    assert [sum(z.conjugate()**2*v[i] for z, v in zip(phases, vectors))
            for i in range(4)] == [0, 0, 0, 12]

    for a, b in ((1, 1), (4, 3), (100, 1)):
        w = a*a+b*b
        p, t = Fraction(a*a, w), Fraction(b*b, w)
        # Missing ray y=(b,a)/sqrt(w). The block of M at one third kills it.
        lam = Fraction(1, 3)
        left, right = ((1-lam)*weight/2 for weight in (p, t))
        cross = -lam*a*b/w
        assert (left*b+cross*a, right*a+cross*b) == (0, 0)
        # Derivative of the block is diag(p,t)/2 - |x><x|.
        assert (p*b*b+t*a*a)/(2*w)-Fraction((2*a*b)**2, w*w) == -3*p*t
        k = 2 - (t*(1+t)+p*(1+p))/3
        assert k == (4+2*p*t)/3
        assert 2*(1+k)-4 >= 4*p*t

    for d in (4, 9, 128, 5000):
        for c in (Fraction(1, 4), Fraction(2, 3), Fraction(1)):
            lam = Fraction(1, 3)+c/d
            score = 2*(d-1)*3*(d*(1+lam)-2)/4
            gain = score-2*(d-1)**2
            assert gain == (3*c/2-1)*(d-1)
            if c == 1:
                assert gain*2/(d*d-1)**2 == Fraction(d-1, (d*d-1)**2)


def check_joint_comparison():
    """Derive the two radicals from rational block entries and certify a finite win."""
    lam = Fraction(19, 20)
    h = (1-lam)/2
    p, t = Fraction(3, 5), Fraction(2, 5)
    q = t/2
    # Each row gives both diagonals and the squared off-diagonal entry.
    joint = (h*p, h*t, lam**2*p*t)
    marginal = (h*p+(1-h)*q, h*q, lam**2*p*q)
    for block, trace, radicand in ((joint, 5, 34657), (marginal, 43, 19009)):
        left, right, cross = block
        assert left*right < cross
        assert 200*(left+right) == trace
        assert 200**2*((left-right)**2+4*cross) == radicand

    lower_j, lower_r = Fraction(18616, 100), Fraction(13787, 100)
    assert lower_j**2 < 34657 and lower_r**2 < 19009 < 143**2
    product_ceiling = (3*lam-1)/2
    margin = (lower_j+2*lower_r-91)/400-product_ceiling
    assert margin == Fraction(9, 4000)
    assert 5000*margin > Fraction(19, 2)


def main():
    check_qubit_prior(check_bell_protocol())
    print("Bell outcomes, qubit prior diagram, and 5/6 versus 13/18 passed.")
    check_qutrit_two_level()
    print("Qutrit two-level carry: Weyl receiver 27/64 and upper bound 355/816 passed.")
    check_channel_boundary()
    check_noisy_product()
    check_carry_signal()
    check_crossover()
    check_joint_comparison()
    print("Carry signal, crossover identities and joint win at retention 19/20 passed.")
    print("Noisy plane spectrum, Pauli simulation, product crossing, slope and dimension checks passed.")
    check_qutrit_rank_two()
    print("Qutrit rank-two optimum and strict improvement interval passed.")
    for dimension in range(2, 101):
        effect = check_fair_ppt(dimension)
        check_separable_witness(dimension, effect)
        check_memory_benchmarks(dimension)
        if dimension >= 4:
            check_higher_dimensional_certificates(dimension)
    print("Higher-dimensional determinant and secular certificates passed for d=4 through d=100.")
    print("Fair-label PPT, separable and carry benchmarks passed for d=2 through d=100.")


if __name__ == "__main__":
    main()
