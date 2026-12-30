# Three ordinary rows realizing the dimensions of the terminal kernel

Date: 2026-12-05T23:56:58+09:00
Agent: Codex (disk_sink_test_objects, with the last numerical consequence by the lead)
Status: proved/agent, without independent audit or owner check

Work over ℂ with the collapsed disk of weight R≥4, and let B be obtained by removing the terminal colored vertices q=(y,0) and x=(y,1). Its restricted modules are Y_i. Their original terminal kernel K_i is the cycle space in height zero at y and maps onto the i-dimensional coefficient V_i, with the height-zero boundaries as kernel. Write P_u for the right representable of a vertex u of B, so P_u⊗_B Y_i=Y_i(u).

The row K_C=ker(C_q→C_x) has its projective presentation

    0 → P_(y,−2) → P_(y,−1) → K_C → 0.

Both original objects are ordinary right path rows into the indicated terminal sites and the map between representables is the output vertical. The identification follows from the normal basis with the output vertical on the left. On Y_i, the bottom vertical is injective, and the induced map from K_C⊗Y_i into K_i identifies its image with the boundaries there, since horizontal cohomology is concentrated in height zero. In particular K_C has zero positive Tor on every Y_i. At R=4 its ordinary tensor has dimension 848i. The row calculation and the terminal dimensions are established in the [row deformation](2026-12-05-233221-a-deformation-cancelling-both-tor-groups-of-the-terminal-row.md) and [single-sink calculation](2026-12-05-233221-single-sink-attachments-and-linear-tor-growth-on-the-disk.md).

Take o=(first plain 0,0) and o⁺=(first plain 0,1) and introduce the simple right row C at o⁺. At o the only incoming path is the identity. The only proper incoming path into o⁺ is the vertical from o, since the first plain origin is horizontal-minimal. Thus

    0 → P_o → P_o⁺ → C → 0.

Here Y_i(o)=V_i and Y_i(o⁺)=0. Consequently C⊗Y_i=0 and Tor₁(C,Y_i)=V_i. The three ordinary rows K_C, P_o and C all have projective dimension at most one. Their direct sum has ordinary tensor of dimension dim K_i and first Tor of dimension i, with no other positive group. At weight four these are 849i and i, exactly the two multiplicities required for a scalar sink of slope 849. For the induced marks, the resulting degree-one Yoneda comparison is zero. Every map Y_j→D(K_C⊕P_o⊕C) lands in D(K_C⊕P_o) since C⊗Y_j=0. This summand contributes no first extensions from any Y_i. Here D is the vector-space dual.

In fact no module with a three-step filtration whose successive quotients are one of each of these three rows can give a bijective Yoneda comparison on any pair of marks. Let T=K_C⊕P_o. Every such module N is an extension

    0 → T → N → C → 0.

To see this, Ext¹(P_o,−)=0. The projective presentation of K_C gives Ext¹(K_C,P_o)=Ext¹(K_C,C)=0 because both rows vanish at (y,−2). In a filtration, adjacent quotients with C below and either of the other two rows above can therefore be interchanged: the corresponding subquotient splits. This places C at the top and splits the submodule T.

Extensions in this order are classified by T(o)/im T(o⁺) from the simple row presentation. The K_C entry at the first origin is the space of horizontal words of degree −1 into the terminal horizontal site y, since division by the output vertical leaves precisely the horizontal words. The only possibilities are c₀ and the six pₓ generators, all continued by the unique permitted base path. Indeed they have degree −1 and cost R, while any diagonal relation has cost R and would require a further degree-zero crossing, of positive cost. Pairing a diagonal relation with a cost-zero cᵣ has degree zero. Two negative letters have cost above the limit and pᵣ has cost R+3. There are no degree −2 words into y, giving K_C(o⁺)=0. Hence an extension is specified by a scalar t at P_o(o) and a linear combination h of these seven words in K_C(o).

On the i-th mark its connecting map Tor₁(C,Y_i)→T⊗Y_i sends v to the pair comprising tv and the class of h on the first initial generator at y in height −1. The class is viewed modulo the image of the height −2 differential. This is the usual pushout of the projective presentation classified by (h,t). Under the identification with the boundaries in K_i its second coordinate is ±(d h) applied to the initial generator, since the generator is closed. The differential on the seven-dimensional space of words is injective. The six pₓ on the two branches give the differences xₐp₀−p₀xₐ using the respective branch, with the twist fixing x. Their twelve leading words are distinct. The differential of c₀ also has a nonzero bare p₀ term from the branch cone, absent in the six other differentials. Terminal padding introduces no relation among these words. Since the underlying graded horizontal module of the mark is free on its generators, any nonzero d h on the first initial generator has rank i. The short exact sequence of rows therefore has injective connecting map whenever (h,t)≠0. The Tor sequence gives Tor₁(N,Y_i)=0 for every nonsplit such extension and every i. The positive source first extensions always have a zero comparison target in this case. The split case was treated above.

For the split row at weight four, the [scalar-sink fiber](2026-12-05-234513-scalar-sink-lifts-of-the-restricted-disk-marks.md) therefore gives dim Ext¹(F_i,F_j)=dim Ext²(F_i,F_j)=849ij and zero extensions in every higher degree. The algebra has global dimension three.
