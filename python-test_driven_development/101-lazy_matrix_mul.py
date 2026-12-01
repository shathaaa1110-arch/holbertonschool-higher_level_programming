#!/usr/bin/python3
"""Multiply arrays with the NumPy 1.15 behavior required by this exercise."""
import numpy as np


def lazy_matrix_mul(m_a, m_b):
    """Return a NumPy product while preserving the specified error contract."""
    try:
        left, right = np.asarray(m_a), np.asarray(m_b)
    except ValueError:
        raise TypeError("Object arrays are not currently supported")
    dtype = np.result_type(left.dtype, right.dtype)
    if dtype.hasobject:
        raise TypeError("Object arrays are not currently supported")
    left, right = left.astype(dtype), right.astype(dtype)
    if left.ndim == 0 or right.ndim == 0:
        raise ValueError("Scalar operands are not allowed, use '*' instead")
    axis = 0 if right.ndim == 1 else right.ndim - 2
    if left.shape[-1] != right.shape[axis]:
        return np.dot(left, right)
    if left.ndim == right.ndim == 1:
        subscripts = "i,i"
    elif left.ndim == 1:
        subscripts = "i,...ij"
    elif right.ndim == 1:
        subscripts = "...i,i"
    else:
        subscripts = "...ij,...jk"
    return np.einsum(subscripts, left, right)
