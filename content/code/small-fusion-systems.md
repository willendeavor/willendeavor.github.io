Title: Small Fusion Systems
Date: 2026-02-08
Order: 3
Summary: A catalogue of more than 6,100 saturated fusion systems on small *p*-groups, and the MAGMA package that most of them come from. The package is a refactored and extended version of the one by Chris Parker and Jason Semeraro.
Picture: code/fusion-systems-library.svg
Picture_alt: A grid of how many fusion systems the library has for groups of order p to the n. For p = 2, n runs from 3 to 10, with the most, 500, at n = 7. For p = 3, n runs from 3 to 9, with the most, 1,318, at n = 6. For p = 5, n runs from 3 to 8, with the most, 419, at n = 5. For p = 7, n runs from 3 to 6, with the most, 194, at n = 6.
Number: 5,937 = fusion systems in the library, counted by the order of the group
Shots: code/fusion-systems-library.svg = A grid of how many fusion systems the library has for groups of order p to the n. For p = 2, n runs from 3 to 10, with the most, 500, at n = 7. For p = 3, n runs from 3 to 9, with the most, 1,318, at n = 6. For p = 5, n runs from 3 to 8, with the most, 419, at n = 5. For p = 7, n runs from 3 to 6, with the most, 194, at n = 6; code/catalogue-entry.webp = The catalogue's page for fusion system 27.1, on a group of order 27. It lists its properties, such as its two classes of essential subgroups and the finite group it comes from, PSL(3,3); code/fusion-systems-subgroups.svg = A diagram of the subgroups of a group S of order 27. Below S are four subgroups of order 9, with the two essential ones, E1 and E2, boxed. Below those are 13 of order 3: the centre Z and the three others in each of E1 and E2 are blue, and the remaining six are white
Shots_note: In the middle, the catalogue's page for the fusion system of PSL(3,3) at the prime 3. On the right, the subgroups of the group it's on, which has order 27. The fusion system treats the seven blue ones as the same.
Button: See the project
Share: code/fusion-systems-share.png
Facts: Catalogue = <a href="/fusion-catalogue/">Small Fusion Systems</a>; Library = 5,937 fusion systems, counted here by the order of the group; Package = Version 2.7.6, written for MAGMA, a computer algebra system; Source = <a href="https://github.com/willendeavor/fusion-systems">GitHub</a>, under the MIT licence

## The catalogue

The [catalogue](/fusion-catalogue/) has a page for each fusion system: its essential subgroups, whether it comes from a finite group, and the papers that describe it. You can search and filter them, download the data, or load any of them into GAP. The [Maths page](/maths/) says what fusion systems are.

It covers the 5,937 fusion systems in the library of my MAGMA package and 230 more that were added later. It isn't a classification. For most orders only some of the groups have been searched, and the catalogue says which.

## The library

In MAGMA, the library is called SmallFusionSystems, and works like MAGMA's own SmallGroups library. `SmallFusionSystem(27, 1)` loads the first fusion system over a group of order 27, so nobody has to wait for it to be worked out again.

## The MAGMA package

The package makes a fusion system something you can create, test and compare in MAGMA, as you already can with groups.

- **Create:** from a finite group, or from the essential subgroups and their automorphism groups
- **Search:** find the saturated fusion systems on a given *p*-group. By default, that means those with *O*<sub>*p*</sub>(*F*)&nbsp;=&nbsp;1 and *O*<sup>*p*</sup>(*F*)&nbsp;=&nbsp;*F*
- **Test:** whether a fusion system is saturated, whether two are isomorphic, and what the core and focal subgroup are
- **Combine and split:** make direct products, and work out whether a fusion system is one
- **Look up:** load a fusion system from the library, or find out which one you have

## An example

This makes the fusion system of SL(3,3) at the prime 3, then finds it in the library.

```text
> F := GroupFusionSystem(SL(3,3),3);
> F;
Saturated fusion system F over a p-group S of order 3^3
S is SmallGroup(27, 3) and isomorphic to He3
F has 2 classes of essential subgroups
The orders of the essential subgroups are [ 9, 9 ]
The orders of the Out_F(E) are [ 48, 48 ]
The order of Out_F(S) is 4
F is isomorphic to the group fusion system of PSL(3,3)
> IdentifyFusionSystem(F);
Input fusion system is small fusion system <27, 1>
<27, 1>
```

## Where it came from

Chris Parker and Jason Semeraro wrote [the original package](https://github.com/chris1961parker/Fusion-Systems), described in their paper "Algorithms for fusion systems with applications to *p*-groups of small order". I began by refactoring it to make the code easier to read and better documented, partly to get up to speed with Git, documentation and tests. My version adds the library and support for direct products, using results from [my thesis](/maths/). Please cite their work too if you use the catalogue.

## What comes next

Direct products and other ways to build fusion systems continue in [FusionConstructions](/code/fusion-constructions/), a package for GAP that isn't public yet. Planned features and known problems of the MAGMA package are [listed on GitHub](https://github.com/willendeavor/fusion-systems/issues).
