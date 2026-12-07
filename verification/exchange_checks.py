"""Finite checks for the uniform exchange ring, Slater cuts and coherent projection."""
from itertools import combinations
from math import comb

import numpy as np
from scipy.linalg import eigh


def exchange_bond(length, first):
    """Spin exchange with coupling one, in the singly occupied spin basis."""
    second = (first + 1) % length
    bond = np.zeros((2**length, 2**length))
    for label in range(2**length):
        unlike = ((label >> first) ^ (label >> second)) & 1
        bond[label, label] = -0.25 if unlike else 0.25
        if unlike:
            bond[label ^ (1 << first) ^ (1 << second), label] = 0.5
    return bond


def check_ring_energies(require):
    singlet = np.array([0., 1., -1., 0.]) / np.sqrt(2)
    records = []
    for length in (4, 6, 8):
        bonds = [exchange_bond(length, i) for i in range(length)]
        hamiltonian = sum(bonds)
        projectors = [0.25 * np.eye(2**length) - bond for bond in bonds]
        require(all(np.allclose(p @ p, p) for p in projectors), "Bond singlet projectors")
        energies, vectors = eigh(hamiltonian, subset_by_index=[0, 0])
        neel = np.zeros(2**length)
        neel[sum(1 << i for i in range(0, length, 2))] = 1
        dimer = np.array([1.])
        for _ in range(length // 2):
            dimer = np.kron(dimer, singlet)
        for state, expected_energy, fractions in [
            (neel, -0.25, [0.5, 0.5]), (dimer, -0.375, [1., 0.25]),
            (vectors[:, 0], energies[0] / length, None),
        ]:
            energy = state @ hamiltonian @ state / length
            matching = [sum(state @ p @ state for p in projectors[i::2]) / (length // 2)
                        for i in (0, 1)]
            require(np.isclose(np.mean(matching), 0.25 - energy), "Energy-to-matching identity")
            require(np.isclose(energy, expected_energy), "Reference exchange energy")
            if fractions is not None:
                require(np.allclose(matching, fractions), "Explicit matching fractions")
        records.append({"sites": length, "ground_energy_per_site": float(energies[0] / length)})
        if length == 4:
            # Optimize over every subset in this fixed orbital basis and spin sector.
            sector = [i for i in range(16) if i.bit_count() == 2]
            optimum = [min(np.linalg.eigvalsh(hamiltonian[np.ix_(subset, subset)])[0]
                           for subset in combinations(sector, k)) / length
                       for k in range(1, len(sector) + 1)]
            require(np.allclose(optimum, [-.25, -.30177670, -.34150635,
                                          -.40450850, -.45571891, -.50]),
                    "Best energy of each fixed-orbital spin-balanced CI dimension")
            records[-1]["best_energy_by_selected_dimension"] = [float(x) for x in optimum]
    return records


def contraction_matrix(amplitudes, particles):
    """Balanced exterior contraction in sorted mode bases, with fermionic signs."""
    half = particles // 2
    labels = list(combinations(range(2 * particles), half))
    matrix = np.zeros((len(labels), len(labels)), dtype=complex)
    for i, left in enumerate(labels):
        for j, right in enumerate(labels):
            if set(left).isdisjoint(right):
                sign = (-1)**sum(a > b for a in left for b in right)
                matrix[i, j] = sign * amplitudes.get(tuple(sorted(left + right)), 0.)
    return matrix


def check_particle_cuts(require):
    sites = 4
    rng = np.random.default_rng(39)
    singlet = np.array([0., 1., -1., 0.]) / np.sqrt(2)
    cases = [
        ("neel", np.eye(16)[5], 6),
        ("dimer", np.kron(singlet, singlet), 18),
        ("generic_spin", rng.normal(size=16) + 1j * rng.normal(size=16), 24),
    ]
    ranks = {}
    for name, state, expected in cases:
        amplitudes = {tuple(2*i + ((label >> (sites-1-i)) & 1) for i in range(sites)): value
                      for label, value in enumerate(state)}
        matrix = contraction_matrix(amplitudes, sites)
        spin_cut_ranks = []
        for left in combinations(range(sites), sites // 2):
            right = [i for i in range(sites) if i not in left]
            block = state.reshape((2,) * sites).transpose(*left, *right).reshape(4, 4)
            spin_cut_ranks.append(int(np.linalg.matrix_rank(block)))
        rank = int(np.linalg.matrix_rank(matrix))
        require(rank == sum(spin_cut_ranks) == expected, "Direct sum of spin Schmidt matrices")
        ranks[name] = {"particle_cut_rank": rank, "spin_cut_ranks": spin_cut_ranks}
    orbitals = rng.normal(size=(8, 4)) + 1j * rng.normal(size=(8, 4))
    determinant = {label: np.linalg.det(orbitals[list(label)]) for label in combinations(range(8), 4)}
    rank = int(np.linalg.matrix_rank(contraction_matrix(determinant, sites)))
    require(rank == comb(sites, sites // 2), "Contraction rank of a global complex Slater determinant")
    ranks["delocalized_slater"] = {"particle_cut_rank": rank}
    return ranks


def check_projection(require):
    # Basis |a_up a_down b_up b_down>. Cross terms differ by fermionic exchange.
    atoms = []
    for phase in (1, -1):
        v = np.zeros(16)
        v[[12, 9, 6, 3]] = np.array([1, phase, -phase, 1]) / 2
        atoms.append(v)
    mask = np.zeros(16)
    mask[[10, 9, 6, 5]] = 1
    seeds, accepted, signs = [np.ones(1)], [np.ones(1)], [1]
    records = []
    for dimers in (1, 2, 3):
        seeds = [np.kron(x, y) for x in seeds for y in atoms]
        accepted = [np.kron(x, mask * y) for x in accepted for y in atoms]
        signs = [s*t for s in signs for t in (1, -1)]
        target = accepted[0] * np.sqrt(2**dimers)
        require(np.allclose(np.array(seeds) @ np.array(seeds).T, np.eye(2**dimers)),
                "Orthonormal bonding/antibonding determinant seeds")
        probabilities = []
        for k in range(1, 2**dimers + 1):
            output = sum(s*v for s, v in zip(signs[:k], accepted[:k])) / np.sqrt(k)
            probability = float(output @ output)
            require(np.isclose(probability, k / 2**dimers), "Exact heralding probability")
            require(np.isclose((output @ target)**2, probability), "Exact conditional dimer output")
            probabilities.append(probability)
        records.append({"dimers": dimers, "acceptance_by_dimension": probabilities})
    return records


def run_exchange_checks(require):
    return {"rings": check_ring_energies(require),
            "exterior_contractions": check_particle_cuts(require),
            "coherent_projection": check_projection(require)}
