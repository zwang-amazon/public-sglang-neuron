import sglang_neuron.kernels as kernels


def test_every_kernel_is_exported():
    for name in ("fused_add_rmsnorm", "gelu", "rmsnorm", "softmax"):
        assert callable(getattr(kernels, name))
    assert sorted(kernels.__all__) == ["fused_add_rmsnorm", "gelu", "rmsnorm", "softmax"]
