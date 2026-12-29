Title: Fusion<wbr>Constructions
Date: 2026-12-22
Order: 4
Summary: A GAP package that makes new fusion systems from ones you already have. It builds direct products, subsystems, quotients and various constructions from papers. It also allows you to find factors or components of a given fusion system, if possible. It's free to download from GitHub.
Picture: code/subsystems.svg
Picture_alt: A diagram of eight fusion systems. At the top is that of Aut(Alt(6)). Below it are PGL2(9), M10, Sym(6) and the normaliser of S. The first three all contain Alt(6). Sym(6) also contains the normaliser of E, and the normaliser of S contains the centraliser of U. The fusion systems of Aut(Alt(6)), PGL2(9), M10, Sym(6) and Alt(6) are boxed in blue
Shots: code/subsystems.svg = A diagram of eight fusion systems. At the top is that of Aut(Alt(6)). Below it are PGL2(9), M10, Sym(6) and the normaliser of S. The first three all contain Alt(6). Sym(6) also contains the normaliser of E, and the normaliser of S contains the centraliser of U. The fusion systems of Aut(Alt(6)), PGL2(9), M10, Sym(6) and Alt(6) are boxed in blue; code/product-systems.svg = A diagram of six fusion systems. At the top is A wreath C2. Below it are three of index 2: A times A, which is boxed in blue, and two unnamed ones. All three contain (L times L).2, which contains L times L, also boxed in blue
Shots_note: On the left, some of the fusion systems inside that of Aut(Alt(6)) at the prime 2. On the right, fusion systems the package finds around a direct product. Only the two in blue are direct products themselves.
Button: See the package
Share: code/fusion-systems-share.png
Facts: Stage = Version 0.10.0, still in development; Written for = GAP, a free computer algebra system; Builds on = <a href="https://github.com/semeraro3733-glitch/FusionSystems">FusionSystems</a>, the GAP package by Chris Parker and Jason Semeraro; Source = <a href="https://github.com/willendeavor/FusionConstructions">GitHub</a>, under the MIT licence; Diagram = Subsystems of the fusion system <i>F</i> of Aut(Alt(6)) at the prime 2, redrawn from one the package made. Blue marks those of 2-power index. <i>N</i> is a normaliser and <i>C</i> a centraliser

## What it does

With groups, you can take a normaliser, quotient by a normal subgroup, or break a group into simpler ones, and these operations are all available in GAP and MAGMA. This package does the same kind of thing for fusion systems. It began with direct products, the subject of [my thesis](/maths/), and now covers much more.

- **Products:** build direct products, decide whether a fusion system is one, and find the factors that can't be split any further.
- **Subsystems:** make normalisers, centralisers, and the subsystems of *p*-power index or of index prime to *p*.
- **Quotients:** quotient a fusion system by a strongly closed subgroup.
- **Normal subsystems:** list them all, test whether a fusion system is simple, and find its components.
- **Constructions from papers:** reduce a fusion system, or add and remove essential subgroups.
- **Diagrams:** draw the important subsystems and how they fit together, similar to a Hasse diagram.

## Products

My thesis asks when a fusion system on a direct product of two groups has to split into one for each. The package works that out for a given fusion system. It also finds the fusion systems that sit inside a direct product of fusion systems without being one themselves.

There are theorems that say when a fusion system has to split. The package says which of them apply to a fusion system, then checks separately whether what they predict is true. Some of the rules are based on unpublished results. Those are labelled as experimental, and are only used if you ask for them. They are 90% settled but, as always, the last 10% takes the most effort.

## Subsystems and quotients

Every subsystem the package makes knows which fusion system it came from. That means you can compare two of them, or ask whether one contains a copy of the other. If you need a kind of subsystem that isn't there, you can give the package a rule for it.

It can also list all the normal subsystems of a fusion system. From those you can tell whether it's simple, much as you would for a group. For larger fusion systems, finding just the components is a lot faster.

## Constructions from papers

These come from published papers, each with a theorem behind it that says when the result is saturated. The package checks the theorem's conditions or tests the result.

- **Reduction:** strip a fusion system down to a smaller one, as Andersen, Oliver and Ventura do.
- **Pruning:** remove a class of essential subgroups, from a paper by Parker and Semeraro.
- **Adding essential subgroups:** the other way round, from a theorem of Semeraro. This can build an exotic fusion system, which doesn't come from any finite group, from just a *p*-group and some automorphisms.
- **Products with a subgroup:** combine a normal subsystem with a subgroup, from work by Aschbacher and Henke.
- **Components:** find the components and the generalised Fitting subsystem, which Aschbacher brought over from finite groups.

## Some examples

This takes the product of the fusion system of PSL(3,3) at the prime 3 with itself, then asks what kind of fusion system the result is.

```text
gap> LoadPackage( "FusionConstructions" );;
gap> F := GroupFusionSystem( PSL( 3, 3 ), 3 );;
gap> P := DirectProductFusionSystem( F, F );;
gap> SplittingOfFusionSystem( P ).type;
"product"
```

This time the prime is 2. The centraliser of an involution in PSL(3,3) is GL(2,3), and the same is true of their fusion systems.

```text
gap> F := GroupFusionSystem( PSL( 3, 3 ), 2 );;
gap> C := CentralizerSubsystem( F, Center( UnderlyingGroup( F ) ) );;
gap> IsIsomorphicFusionSystems( C, GroupFusionSystem( GL( 2, 3 ), 2 ) );
true
```

Reducing the fusion system of Sym(6) × Sym(4) leaves that of Alt(6).

```text
gap> G := DirectProduct( SymmetricGroup( 6 ), SymmetricGroup( 4 ) );;
gap> R := ReductionOfFusionSystem( GroupFusionSystem( G, 2 ) );;
gap> IsIsomorphicFusionSystems( R, GroupFusionSystem( AlternatingGroup( 6 ), 2 ) );
true
```

## Getting it

The package is [on GitHub](https://github.com/willendeavor/FusionConstructions), with instructions for installing it, a [guide full of small examples](https://github.com/willendeavor/FusionConstructions/blob/main/EXAMPLES.md) and a [manual](https://github.com/willendeavor/FusionConstructions/blob/main/doc/manual.pdf). It needs GAP 4.11 or later, and Parker and Semeraro's FusionSystems.

## How it's tested

The answers are compared with finite groups, where they can be worked out directly, and with fusion systems from the catalogue. The examples in the guide and the manual are run as tests too.

## Use in the catalogue

I wrote the package alongside the [Small Fusion Systems](/code/small-fusion-systems/) catalogue. It found 1,072 direct products there that weren't recorded as products before. Those results are unpublished and haven't been reviewed, so the catalogue labels them and counts them separately.

## Where it came from

The package extends [FusionSystems](https://github.com/semeraro3733-glitch/FusionSystems), the GAP package by Chris Parker and Jason Semeraro, and needs it to run. If you use mine, please cite their work too: their repository, and their paper ["Algorithms for fusion systems with applications to *p*-groups of small order"](https://arxiv.org/abs/2003.01600). The first functions for direct products came from my MAGMA package, which is part of [Small Fusion Systems](/code/small-fusion-systems/).
