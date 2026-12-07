# Two examples of an inference trajectory

[Collection](../README.md) · [Mathematical guide](../docs/information.md) · [Operator programs](../docs/programs.md)

## An exact information budget

Run from the root with Python 3.8 or later. The [program](information_budget.py) enumerates the possible worlds; it requires no model, dataset, network, or additional package.

```sh
python3 examples/information_budget.py
python3 examples/information_budget.py --noise 0.2 --call-cost 0.35
python3 examples/information_budget.py --check
```

**1. Can accuracy rise without new evidence?** Let two fair independent bits be $A,B$, and let the target be $A\oplus B$ (1 if the bits differ). The initial state is $(A,B)$. An internal operation rewrites it as $(A\oplus B,B)$. A fixed readout always returns the first coordinate. Both states fully determine the target: each contains exactly one bit of information about it. The readout nevertheless improves from 50% to 100% accuracy. This makes the distinction in §3.1 concrete: access to a useful consequence and information about the world are different quantities.

**2. When is a new observation worth buying?** The second system starts with a constant state. An external source reports a uniformly distributed target bit correctly with probability $1-q$. The program compares retaining that report, replaying an identical copy, and discarding it. With the default $q=0.2$:

| Measurement | Value | Interpretation |
| --- | ---: | --- |
| Information in the initial state | 0 bits | The initial guess has 50% accuracy. |
| Information in the reply given the initial state | 0.278072 bits | The ideal binary channel supplies $1-h_2(0.2)$ bits, where $h_2$ is binary entropy. |
| Information retained if the reply becomes the state | 0.278072 bits | The one-step bound is tight here. The unchanged readout reaches 80% accuracy. |
| Additional information in replaying the same reply | 0 bits | The first copy is already in the state. An independent second measurement would be a different experiment. |
| Information retained if the reply is discarded | 0 bits | Acquisition is paid for even when none of its information survives. |

Suppose a correct answer earns one unit and a call costs 0.10. Stopping immediately has expected utility 0.50; acquiring and retaining the observation has utility 0.80 − 0.10 = 0.70. Raising the price to 0.35 reverses the choice: 0.45 versus 0.50. The threshold is $0.5-q$; equality yields a tie. The decision compares **reward and cost in the same units**, not bits and dollars. Internal compute is free in this small example.

These are companion illustrations of the information bound and decision criterion. They do not estimate information in a real model, implement the full system bottleneck, or report an experiment from the paper.

## A trace with provenance

The [museum trace](museum-trace.json) records observable events, example operator labels, and costs for the scenario in the [program guide](../docs/programs.md). The fictional catalog supplies one observation at step 2; the later identification reuses its source ID. The working identification key was present from the beginning. This is the distinction a real record needs to preserve if an analyst is to avoid counting a source twice.
