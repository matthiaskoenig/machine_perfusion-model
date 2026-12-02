#set page(paper: "a4", margin: 2cm)
#set text(size: 10pt)
#set heading(numbering: "1.1")
#set math.equation(numbering: "(1)")
// a table longer than a page continues on the next page, its
// caption above it and its header repeated
#show figure.where(kind: table): set block(breakable: true)
#show figure.where(kind: table): set figure.caption(position: top)

#align(center, text(size: 16pt, weight: "bold")[Rat liver in a normothermic machine perfusion: fit NMP])

= Methods: Rat liver in a normothermic machine perfusion: fit NMP

== Parameters and data

35 parameters were optimized: permeability of the exchange of oxygen between sinusoid and cells (#raw("PS_O2")), permeability of the uptake of the oxygen of the carrier (#raw("PS_HB")), maximal secretion of bile salts into the bile (BSEP) (#raw("BSEP_Vmax")), maximal ATP use of the restoration after the ischemia (#raw("REP_Vmax")), ATP of the restoration after the procurement (#raw("REP_cap")), additional restoration per reference time of warm ischemia (#raw("REP_wi")), ROS by the reverse electron transport per oxidized succinate (#raw("RET_f")), maximal beta-oxidation of fatty acids (#raw("FAO_Vmax")), activation energy of the rates (#raw("Ea")), trigger of necrosis by the signal alone (#raw("NEC_f_sig")), Vmax glucose import (#raw("GLCIM_Vmax")), Vmax glycogenolysis (#raw("GLGP_Vmax")), Vmax glycolysis (#raw("GLC2PYR_Vmax")), Vmax ATP use (#raw("ATPU_Vmax")), rate constant of the oxygenator (oxygen) (#raw("k_oxy")), rate constant of the release of cytoplasmic HMGB1 into the sinusoid (#raw("HMGB1X_k")), content of the signal released by a dying cell (#raw("DAMP_content")), signal of the half drive of the ROS production (#raw("DAMP_Km")), Vmax ROS production (#raw("ROSP_Vmax")), oxygen of half the hypoxia (#raw("ROSP_o2")), time constant of the injury of a cell before necrosis (#raw("NEC_tau")), ATP of half the energy deficit of necrosis (#raw("NEC_atp")), maximal rate of necrosis (#raw("NEC_k")), rate constant of the translocation of HMGB1 at a saturating drive (#raw("HMGB1R_k")), ROS of the half drive of the translocation of HMGB1 (#raw("HMGB1R_Km_ros")), ALT content of the cells (#raw("ALT_content")), AST content of the cells (#raw("AST_content")), LDH content of the cells (#raw("LDH_content")), maximal bile secretion per volume of cells (#raw("BILE_Vmax")), Km ATP of the bile secretion (#raw("BILE_Km_atp")), Ki ATP of the glycolysis (#raw("GLC2PYR_Ki_atp")), glycogen (cells, start) (#raw("glyc_start")), rate constant of the recovery from the ischemic injury (#raw("WI_k")), suppression of the TCA cycle and the oxidative phosphorylation by the full ischemic injury (#raw("WI_ox")) and rate constant of the death of cells by the full ischemic injury (#raw("WI_nec")).

A fit mapping is a curve of a study, the data and the observable of the model it is compared with. The fit has 118 fit mappings of training data with 498 data points, whose residuals enter the objective. The fit was set up and run with sbmlsim #cite(<Koenig2026_sbmlsim>).

== Objective function

The parameters were estimated by minimizing the objective function

$ F(arrow(p)) = 1/2 sum_k sum_i rho(w_(i,k) r_(i,k)(arrow(p))^2) $

where $k$ runs over the fit mappings of the training data and $i$ over their data points, $r_(i,k)$ is the residual, $w_(i,k) = w_k w^p_(i,k)$ the weight of the data point and $rho$ the loss function, applied to the squared weighted residual $z = w_(i,k) r_(i,k)^2$. The loss function is linear, $rho(z) = z$, i.e. a standard least squares problem.

The residuals are normalized by the mean $overline(y)_k$ of the data of their curve, which makes curves of different quantities and magnitudes comparable:

$ r_(i,k) = (y_(i,k) - f_k(x_(i,k), arrow(p))) / overline(y)_k $

The weight of curve $k$ is $w_k = n_k / N_k$, the weight $n_k$ of its fit mapping (the weight its fit mapping collection assigns, 1 by default, or, for a collection which uses the weights of its mappings, the weight of the mapping, by default the number of subjects of its data) divided by the number $N_k$ of its data points.

14 fit mappings of the training data have a different number of subjects in the rows of their data. Every data point of such a mapping is weighted with the number of subjects of its own row, $n_(i,k)$, in place of $n_k$: a data point which is the mean of $n$ subjects has the variance $sigma^2 / n$, whose inverse is proportional to $n$.

A data point is weighted with the inverse of its coefficient of variation, $w^p_(i,k) = |y_(i,k)| / sigma_(i,k)$, with $sigma_(i,k)$ the standard deviation of the data point, or its standard error for data without a standard deviation. An error of zero is missing, a missing error of a curve with errors is replaced by the largest error of the curve, and the data points of a curve without errors have the weight $w^p_(i,k) = 2$, the weight of a coefficient of variation of 0.5.

== Optimization

The optimizer searched the parameters in log10 space within their bounds; bounds, values and intervals are given in the units of the fit parameters, the units of the table of the parameters.

The objective was minimized in 1 run with the trust region reflective method #cite(<Branch1999>) of sbmlsim-core, the algorithm of the least squares optimizer of SciPy #cite(<Virtanen2020>), with a Jacobian of finite forward differences with the relative step 0.001. A run stopped at the tolerances of the change of the cost, of the parameters and of the gradient, ftol \= $10^(-6)$, xtol \= $10^(-6)$ and gtol \= $10^(-6)$, or after 3500 evaluations.

Every run started from the start values of the parameters.

The parameter set of the run was used.

The models were simulated with sbmlsim-core and its integrator CVODE #cite(<Hindmarsh2005>) with the relative tolerance $10^(-6)$ and the absolute tolerance $10^(-10)$, which for a species in a concentration is multiplied by the initial volume of its compartment. A data point at the time of a change after the start of a simulation, e.g. a dose or the reset of a collection, was compared with the state before the change, except the first data point of a curve with data at later times, which starts a collection and was compared with the state after the change.

== Goodness of fit

The goodness of fit is given per kind of data (training data) by metrics over its $n$ data points with the residuals $e_i = y_i - f(x_i, hat(arrow(p)))$ at the fitted parameters $hat(arrow(p))$, the mean squared error, its root and the root mean squared error normalized by the mean $overline(y)_(k(i))$ of the data of the curve of a point:

$ "MSE" = 1/n sum_(i=1)^n e_i^2, quad "RMSE" = sqrt("MSE"), quad "NRMSE" = sqrt(1/n sum_(i=1)^n (e_i / overline(y)_(k(i)))^2) $

The root mean square of the residuals of the objective, i.e. what the fit minimizes, and the coefficient of determination:

$ "RMSE"_w = sqrt(1/n sum_(i=1)^n rho(w_i r_i^2)), quad R^2 = 1 - (sum_i e_i^2) / (sum_i (y_i - overline(y))^2) $

The predictions of a non-linear model are no linear regression of the data, so $R^2$ can be negative: the prediction is worse than the mean of the data. The information criteria of Akaike #cite(<Akaike1974>) and Schwarz #cite(<Schwarz1978>) with the number $n_p$ of fitted parameters are those of a least squares fit with normally distributed residuals, up to an additive constant, so only differences between models fitted to the same data are meaningful:

$ "AIC" = n ln("MSE") + 2 n_p, quad "BIC" = n ln("MSE") + n_p ln(n) $

The percentage of the data points whose prediction $f_i = f(x_i, hat(arrow(p)))$ lies within twofold of the data is taken over the $n_(+)$ data points with positive data $y_i > 0$ and a positive prediction $f_i > 0$; the others have no ratio and are not counted, and a kind of data without such a point has no percentage:

$ P_2 = 100 / n_(+) abs(\{ i : 1/2 <= f_i / y_i <= 2 \}) $

The goodness of fit plot shows the predictions against the data on logarithmic axes, with the lines of twofold $f = 2y$ and $f = y/2$. The Bland-Altman plot #cite(<Bland1986>) shows the ratio of prediction and data as $d_i = log_10(f_i / y_i)$ against the geometric mean $sqrt(f_i y_i)$ for the data points with positive values, with the bias $overline(d)$ and the limits of agreement $overline(d) plus.minus 1.96 s_d$, with the sample standard deviation $s_d$ of $d_i$, of the training data; they are read as the fold factors $10^(overline(d))$ and $10^(overline(d) plus.minus 1.96 s_d)$.

== Identifiability

The identifiability of the parameters was analysed with the profile likelihood #cite(<Raue2009>) #cite(<Kreutz2013>). The profile of a parameter is the lowest objective with the parameter fixed:

$ "PL"(p_j) = min_(p_(l != j)) F(arrow(p)) $

The other parameters were kept at the optimum, i.e. the profile is a scan of the cost and a lower bound of the profile likelihood. A scan ran from the optimum in both directions in the space of the optimizer, with steps in decades of the parameter, starting at the scale of its parameter, $sqrt(2 Delta F_max) "SE"_j$ with the standard error of the Fisher information at the optimum and the largest rise of a step $Delta F_max$, or at 0.1 without a standard error. A step which raised the objective by more than 0.2 of the distance between the objective at the optimum and the threshold, $Delta F_max$, was reduced by the curvature its rise $Delta F$ gives, to $h sqrt(Delta F_max / (2 Delta F))$, and repeated, down to 0.01, and the step after one which raised it by less than that divided by the factor 2 was enlarged by the factor, up to 1. A scan stopped at the threshold, at the bound of the parameter, at a point which failed or after 50 points.

The confidence intervals are the values at which the profile crosses the threshold of the likelihood ratio test

$ F_"thr" = F_"min" + chi^2_alpha ("df") / 2 $

with $F_"min"$ the lowest objective of the fit and of all profiles and $chi^2_alpha ("df")$ the quantile of the $chi^2$ distribution at the confidence level $alpha = 0.95$ with df \= 1 degrees of freedom, i.e. 1.92 above the lowest objective. The threshold has this confidence level if $F$ is the negative log-likelihood of the data up to a constant, i.e. if the weighted residuals are independent and normally distributed with unit variance; otherwise the level is approximate. A crossing is interpolated between two points of the profile, on the logarithm of a parameter on a logarithmic scale. A parameter is identifiable if its profile reaches the threshold within the scan on both sides of the optimum, i.e. its confidence interval is finite; practically non-identifiable towards the lower bound if its profile reaches the threshold above the optimum but not below it within the scan, which ends at the lower bound or after 50 points; practically non-identifiable towards the upper bound if its profile reaches the threshold below the optimum but not above it within the scan, which ends at the upper bound or after 50 points; practically non-identifiable if its profile reaches the threshold on neither side within the scans, which end at the bounds or after 50 points, and is not flat; and structurally non-identifiable if its profile is flat on both sides. A side of a profile is flat if it rises by less than 0.05 of the distance between the lowest objective and the threshold, and a profile with a point which failed or did not converge is not classified. The profile likelihood is preferred over the intervals of the Fisher information, its intervals are invariant under a transformation of the parameters and can be asymmetric #cite(<Wieland2021>).

The Fisher information is the local alternative to the profiles: it is the Gauss-Newton approximation of the curvature of the objective at the optimum, from the Jacobian $J$ of the weighted residuals of the training data with respect to the parameters $arrow(p)$ in the space of the optimizer, computed by central finite differences with the step $h_j = epsilon max(|p_j|, 1), space epsilon = 0.01$ of the parameter $p_j$:

$ I = J^top J, quad "cov" = sigma^2 I^(-1), quad sigma^2 = (2 F) / (n - n_p) $

with the number $n$ of data points of the training data and the number $n_p$ of parameters. The information has rank 34 of 35, the number of its eigenvalues above $10^(-8)$ of the largest one, and the condition number $1.56 dot 10^(10)$; the covariance of an information of a lower rank is computed with the pseudo-inverse. The Wald intervals are $hat(p)_j plus.minus t_((1+alpha)/2, n-n_p) "SE"_j$ with the standard errors $"SE"_j = sqrt("cov"_(j j))$ at the confidence level $alpha = 0.95$, transformed back into the units of the fit parameters.

== Provenance

The fit NMP\_20261201\_114311\_\_1a3cb was run on 2026-12-01 10:43:32 UTC with sbmlsim 0.60.0 #cite(<Koenig2026_sbmlsim>), sbmlsim-core 0.54.0, libRoadRunner 2.12.0.dev724 #cite(<Welsh2023>), SciPy 1.18.1 #cite(<Virtanen2020>), NumPy 2.5.5 #cite(<Harris2020>) and Python 3.14.10 (seed 1234). The models and data were those of commit #raw("d1d9246f3147ff70316bd39225cd81ed7b4f6acf") of #raw("/home/mkoenig/git/pkdb_models-mp-a") with uncommitted changes; their SHA-256 checksums are listed in #ref(<tab:checksums:NMP_20261201_114311__1a3cb>).

#figure(
  table(
  columns: 2,
  align: (left, left,),
  table.header([File], [SHA-256]),
  raw("pkdb_models/misc/machine_perfusion/data/Bornemann2026/notes.md"),
  raw("e7e8cb4a2ce7..."),
  raw("pkdb_models/misc/machine_perfusion/data/Claussen2020/.Claussen2020_Text.tsv"),
  raw("a175f36c4ada..."),
  raw("pkdb_models/misc/machine_perfusion/data/Dondossola2019/.Dondossola2019_Fig7B.tsv"),
  raw("b53680c2bbbf..."),
  raw("pkdb_models/misc/machine_perfusion/data/Dondossola2019/.Dondossola2019_Table2.tsv"),
  raw("61404539057a..."),
  raw("pkdb_models/misc/machine_perfusion/data/Dondossola2024/.Dondossola2024_Fig1.tsv"),
  raw("16257d274fad..."),
  raw("pkdb_models/misc/machine_perfusion/data/Dondossola2024/.Dondossola2024_Fig4A.tsv"),
  raw("107b17bf3568..."),
  raw("pkdb_models/misc/machine_perfusion/data/Dondossola2024/.Dondossola2024_FigS3.tsv"),
  raw("3700d648c1d1..."),
  raw("pkdb_models/misc/machine_perfusion/data/Dondossola2024/.Dondossola2024_TabS1.tsv"),
  raw("0d322eff96e5..."),
  raw("pkdb_models/misc/machine_perfusion/data/Dondossola2024/.Dondossola2024_Text.tsv"),
  raw("d8c92e4c89de..."),
  raw("pkdb_models/misc/machine_perfusion/data/Dondossola2024/notes.md"),
  raw("8feb5d4abc28..."),
  raw("pkdb_models/misc/machine_perfusion/data/FlowRateNMP/.FlowRateNMP_Bile.tsv"),
  raw("ef66497cf97e..."),
  raw("pkdb_models/misc/machine_perfusion/data/FlowRateNMP/.FlowRateNMP_BloodGas.tsv"),
  raw("0ccd26d5accb..."),
  raw("pkdb_models/misc/machine_perfusion/data/FlowRateNMP/.FlowRateNMP_DonorBile.tsv"),
  raw("065ce253ccf5..."),
  raw("pkdb_models/misc/machine_perfusion/data/FlowRateNMP/.FlowRateNMP_DonorBloodGas.tsv"),
  raw("fe7902a886aa..."),
  raw("pkdb_models/misc/machine_perfusion/data/FlowRateNMP/.FlowRateNMP_DonorEnzymes.tsv"),
  raw("681b20b39146..."),
  raw("pkdb_models/misc/machine_perfusion/data/FlowRateNMP/.FlowRateNMP_DonorHMGB1.tsv"),
  raw("f62836b9dcae..."),
  raw("pkdb_models/misc/machine_perfusion/data/FlowRateNMP/.FlowRateNMP_DonorIndividuals.tsv"),
  raw("4a6e482adef0..."),
  raw("pkdb_models/misc/machine_perfusion/data/FlowRateNMP/.FlowRateNMP_Enzymes.tsv"),
  raw("5acd0c20ad1e..."),
  raw("pkdb_models/misc/machine_perfusion/data/FlowRateNMP/.FlowRateNMP_HMGB1.tsv"),
  raw("40307d60789a..."),
  raw("pkdb_models/misc/machine_perfusion/data/FlowRateNMP/.FlowRateNMP_Histology.tsv"),
  raw("d3004a0592df..."),
  raw("pkdb_models/misc/machine_perfusion/data/FlowRateNMP/.FlowRateNMP_Pressure.tsv"),
  raw("bbb26de0527f..."),
  raw("pkdb_models/misc/machine_perfusion/data/FlowRateNMP/.FlowRateNMP_TabIndividuals.tsv"),
  raw("063eb7f01b15..."),
  raw("pkdb_models/misc/machine_perfusion/data/FlowRateNMP/.FlowRateNMP_TabInterventions.tsv"),
  raw("d85cb1bb1ce6..."),
  raw("pkdb_models/misc/machine_perfusion/data/Haque2020/.Haque2020_Fig3.tsv"),
  raw("638ef80b994f..."),
  raw("pkdb_models/misc/machine_perfusion/data/Haque2020/.Haque2020_Fig4.tsv"),
  raw("b82339fb4ee6..."),
  raw("pkdb_models/misc/machine_perfusion/data/Haque2020/.Haque2020_Fig6.tsv"),
  raw("0b9b032dc48e..."),
  raw("pkdb_models/misc/machine_perfusion/data/Haque2020/.Haque2020_Text.tsv"),
  raw("26d6f8c1886b..."),
  raw("pkdb_models/misc/machine_perfusion/data/Haque2020/notes.md"),
  raw("c8a05fe63a0d..."),
  raw("pkdb_models/misc/machine_perfusion/data/Izamis2013/.Izamis2013_Fig1A.tsv"),
  raw("fa5c3362407d..."),
  raw("pkdb_models/misc/machine_perfusion/data/LITERATURE_EXTRACTION.md"),
  raw("efc8790abfad..."),
  raw("pkdb_models/misc/machine_perfusion/data/Ly2025/.Ly2025_Fig4.tsv"),
  raw("781a58fbefce..."),
  raw("pkdb_models/misc/machine_perfusion/data/Ly2025/.Ly2025_Fig5.tsv"),
  raw("3cb0cdd294e6..."),
  raw("pkdb_models/misc/machine_perfusion/data/Ly2025/.Ly2025_Tab2.tsv"),
  raw("c5319b03ec25..."),
  raw("pkdb_models/misc/machine_perfusion/data/Ly2025/.Ly2025_Tab3.tsv"),
  raw("4104ba9d2dfe..."),
  raw("pkdb_models/misc/machine_perfusion/data/Ly2025/.Ly2025_Tab4.tsv"),
  raw("b99f6653136f..."),
  raw("pkdb_models/misc/machine_perfusion/data/Ly2025/.Ly2025_Text.tsv"),
  raw("f62f73c25b00..."),
  raw("pkdb_models/misc/machine_perfusion/data/Ly2025/notes.md"),
  raw("078c50d030a6..."),
  raw("pkdb_models/misc/machine_perfusion/data/Muth2025/notes.md"),
  raw("03b5d935b1df..."),
  raw("pkdb_models/misc/machine_perfusion/data/Nosser2020/.Nosser2020_Fig4.tsv"),
  raw("117ac2a6f9d6..."),
  raw("pkdb_models/misc/machine_perfusion/data/Nosser2020/.Nosser2020_Text.tsv"),
  raw("2cc4e5fed753..."),
  raw("pkdb_models/misc/machine_perfusion/data/Nosser2020/notes.md"),
  raw("f3b4c424b856..."),
  raw("pkdb_models/misc/machine_perfusion/data/README.md"),
  raw("1fbdbf29651d..."),
  raw("pkdb_models/misc/machine_perfusion/data/Tolboom2009/.Tolboom2009_Fig1.tsv"),
  raw("b32e560ad52e..."),
  raw("pkdb_models/misc/machine_perfusion/data/Tolboom2009/.Tolboom2009_Fig5.tsv"),
  raw("0916e121923c..."),
  raw("pkdb_models/misc/machine_perfusion/data/Tolboom2009/.Tolboom2009_Text.tsv"),
  raw("5fd2437e680f..."),
  raw("pkdb_models/misc/machine_perfusion/data/Tolboom2009/notes.md"),
  raw("d6db215f202c..."),
  raw("pkdb_models/misc/machine_perfusion/data/Vairetti2008/.Vairetti2008_Fig1.tsv"),
  raw("c1dec4d74c13..."),
  raw("pkdb_models/misc/machine_perfusion/data/Vairetti2008/.Vairetti2008_Fig2.tsv"),
  raw("3f4a69b964cd..."),
  raw("pkdb_models/misc/machine_perfusion/data/Vairetti2008/.Vairetti2008_Fig3.tsv"),
  raw("c5c124ac4d3d..."),
  raw("pkdb_models/misc/machine_perfusion/data/Vairetti2008/.Vairetti2008_Tab1.tsv"),
  raw("35d6c7b983f0..."),
  raw("pkdb_models/misc/machine_perfusion/data/Vairetti2008/.Vairetti2008_Tab2.tsv"),
  raw("0c746bc44561..."),
  raw("pkdb_models/misc/machine_perfusion/data/Vairetti2008/.Vairetti2008_Text.tsv"),
  raw("d30e109cabf8..."),
  raw("pkdb_models/misc/machine_perfusion/data/Vairetti2008/notes.md"),
  raw("09842a6036b9..."),
  raw("pkdb_models/misc/machine_perfusion/data/Zimmer2024/.Zimmer2024_TabS2.tsv"),
  raw("430d79a3cae2..."),
  raw("pkdb_models/misc/machine_perfusion/data/Zimmer2024/notes.md"),
  raw("f349d1e4910b..."),
  raw("pkdb_models/misc/machine_perfusion/data/raw/01_bile_WIT.xlsx"),
  raw("e6ea1a974ebe..."),
  raw("pkdb_models/misc/machine_perfusion/data/raw/02_ALT_AST_glucose_LDH.xlsx"),
  raw("e7826009fd16..."),
  raw("pkdb_models/misc/machine_perfusion/data/raw/03_HCO3_K_PH_PO2.xlsx"),
  raw("e3122f911282..."),
  raw("pkdb_models/misc/machine_perfusion/data/raw/04_HMGB1.xlsx"),
  raw("fc59ec516a99..."),
  raw("pkdb_models/misc/machine_perfusion/data/raw/05_PV.pressure.xlsx"),
  raw("94e710c6779b..."),
  raw("pkdb_models/misc/machine_perfusion/data/raw/06_HE_SUZUKI_Individual.tsv"),
  raw("5873b2a644de..."),
  raw("pkdb_models/misc/machine_perfusion/data/raw/combine_flow_rate_data.py.txt"),
  raw("1e085373a56e..."),
  raw("pkdb_models/misc/machine_perfusion/data/raw/donors/BGA-NMP factor_revCBA2-rev xpc (done).xlsm"),
  raw("6be0eb1ecf88..."),
  raw("pkdb_models/misc/machine_perfusion/data/raw/donors/Clinical chemistry-NMP Factors_revCBA-rev xpc(done).xlsx"),
  raw("b4ee75ff17d8..."),
  raw("pkdb_models/misc/machine_perfusion/data/raw/donors/HMGB1 quantification_revCBA-rev xpc(done).xlsx"),
  raw("3a26b1c8fdc9..."),
  raw("pkdb_models/misc/machine_perfusion/data/raw/donors/contamination-revCBA-rev xpc(done).xlsx"),
  raw("5a3c3d41c71e..."),
  raw("pkdb_models/misc/machine_perfusion/data/raw/donors/impact factor-Bile+O2C+WHPV+PV+Stiffness_revCBA-rev xpc (done).xlsm"),
  raw("696ca80fd965..."),
  raw("pkdb_models/misc/machine_perfusion/data/raw/donors/impactor factor-oxygen analysis-revCBA-rev xpc(done).xlsm"),
  raw("9232c682b097..."),
  raw("pkdb_models/misc/machine_perfusion/models/output/models/machine_perfusion_liver_flat.xml"),
  raw("bc0b5dfd2f5a..."),
  ),
  caption: [SHA-256 checksums of the models and data of the fit NMP\_20261201\_114311\_\_1a3cb, their first 12 characters; the full checksums are in the provenance of the result (optimization\_result.json).],
) <tab:checksums:NMP_20261201_114311__1a3cb>

= Results: Rat liver in a normothermic machine perfusion: fit NMP

== Parameters

#figure(
  table(
  columns: 6,
  align: (left, left, right, left, right, left,),
  table.header([Parameter], [Description], [Value \[95% CI\]], [Unit], [Bounds], [Identifiable]),
  raw("PS_O2"),
  [permeability of the exchange of oxygen between sinusoid and cells],
  [7.93 \[7.41, 8.35\]],
  [1\/min],
  [\[1, 2e+03\]],
  [yes],
  raw("PS_HB"),
  [permeability of the uptake of the oxygen of the carrier],
  [1.29 \[1.1, 1.64\]],
  [1\/min],
  [\[1, 5e+03\]],
  [yes],
  raw("BSEP_Vmax"),
  [maximal secretion of bile salts into the bile (BSEP)],
  [0.0595 \[LB, UB\]],
  [mmol\/min\/l],
  [\[0.05, 3\]],
  [no],
  raw("REP_Vmax"),
  [maximal ATP use of the restoration after the ischemia],
  [16.2 \[12.2, 18.1\]],
  [mmol\/min\/l],
  [\[0.1, 100\]],
  [yes],
  raw("REP_cap"),
  [ATP of the restoration after the procurement],
  [139 \[126, 156\]],
  [mmol\/l],
  [\[10, 5e+03\]],
  [yes],
  raw("REP_wi"),
  [additional restoration per reference time of warm ischemia],
  [1.99 \[LB, 3.3\]],
  [dimensionless],
  [\[0.001, 5\]],
  [no (LB)],
  raw("RET_f"),
  [ROS by the reverse electron transport per oxidized succinate],
  [0.000656 \[LB, 0.223\]],
  [dimensionless],
  [\[0.0001, 10\]],
  [no (LB)],
  raw("FAO_Vmax"),
  [maximal beta-oxidation of fatty acids],
  [0.48 \[0.451, 0.49\]],
  [mmol\/min\/l],
  [\[0.0001, 1\]],
  [yes],
  raw("Ea"),
  [activation energy of the rates],
  [8.86e+04 \[8.18e+04, UB\]],
  [J\/mol],
  [\[1.5e+04, 9e+04\]],
  [no (UB)],
  raw("NEC_f_sig"),
  [trigger of necrosis by the signal alone],
  [0.0159 \[LB, 0.0729\]],
  [dimensionless],
  [\[0.001, 1\]],
  [no (LB)],
  raw("GLCIM_Vmax"),
  [Vmax glucose import],
  [0.912 \[0.229, UB\]],
  [mmol\/min\/l],
  [\[0.1, 1e+03\]],
  [no (UB)],
  raw("GLGP_Vmax"),
  [Vmax glycogenolysis],
  [1.36 \[0.679, UB\]],
  [mmol\/min\/l],
  [\[0.02, 10\]],
  [no (UB)],
  raw("GLC2PYR_Vmax"),
  [Vmax glycolysis],
  [6.04 \[4.48, 7.7\]],
  [mmol\/min\/l],
  [\[0.02, 20\]],
  [yes],
  raw("ATPU_Vmax"),
  [Vmax ATP use],
  [19.4 \[19.3, 19.7\]],
  [mmol\/min\/l],
  [\[0.05, 100\]],
  [yes],
  raw("k_oxy"),
  [rate constant of the oxygenator (oxygen)],
  [35.2 \[28.3, 42.7\]],
  [1\/min],
  [\[0.1, 1e+04\]],
  [yes],
  raw("HMGB1X_k"),
  [rate constant of the release of cytoplasmic HMGB1 into the sinusoid],
  [1.07e-06 \[LB, UB\]],
  [1\/min],
  [\[1e-06, 1\]],
  [no],
  raw("DAMP_content"),
  [content of the signal released by a dying cell],
  [2.08 \[1.96, 2.19\]],
  [mmol\/l],
  [\[0.001, 100\]],
  [yes],
  raw("DAMP_Km"),
  [signal of the half drive of the ROS production],
  [0.00559 \[0.00531, 0.00592\]],
  [mmol\/l],
  [\[1e-05, 0.2\]],
  [yes],
  raw("ROSP_Vmax"),
  [Vmax ROS production],
  [4.65 \[2.62, UB\]],
  [mmol\/min\/l],
  [\[0.001, 5\]],
  [no (UB)],
  raw("ROSP_o2"),
  [oxygen of half the hypoxia],
  [0.134 \[LB, 0.19\]],
  [mmol\/l],
  [\[0.13, 0.39\]],
  [no (LB)],
  raw("NEC_tau"),
  [time constant of the injury of a cell before necrosis],
  [31 \[26.1, 35.4\]],
  [min],
  [\[5, 600\]],
  [yes],
  raw("NEC_atp"),
  [ATP of half the energy deficit of necrosis],
  [0.0514 \[0.0288, 0.104\]],
  [mmol\/l],
  [\[0.02, 0.5\]],
  [yes],
  raw("NEC_k"),
  [maximal rate of necrosis],
  [0.00793 \[0.00755, 0.00832\]],
  [1\/min],
  [\[0.001, 1\]],
  [yes],
  raw("HMGB1R_k"),
  [rate constant of the translocation of HMGB1 at a saturating drive],
  [0.00256 \[0.00207, 0.00312\]],
  [1\/min],
  [\[0.0001, 1\]],
  [yes],
  raw("HMGB1R_Km_ros"),
  [ROS of the half drive of the translocation of HMGB1],
  [0.959 \[0.236, UB\]],
  [mmol\/l],
  [\[0.001, 1\]],
  [no (UB)],
  raw("ALT_content"),
  [ALT content of the cells],
  [1.51e+03 \[1.32e+03, 1.71e+03\]],
  [mmol\/l],
  [\[10, 1e+06\]],
  [yes],
  raw("AST_content"),
  [AST content of the cells],
  [2.04e+03 \[1.64e+03, 2.45e+03\]],
  [mmol\/l],
  [\[10, 1e+06\]],
  [yes],
  raw("LDH_content"),
  [LDH content of the cells],
  [1.83e+03 \[1.37e+03, 2.32e+03\]],
  [mmol\/l],
  [\[10, 1e+06\]],
  [yes],
  raw("BILE_Vmax"),
  [maximal bile secretion per volume of cells],
  [0.0058 \[0.00532, 0.00627\]],
  [1\/min],
  [\[7.66e-06, 0.0766\]],
  [yes],
  raw("BILE_Km_atp"),
  [Km ATP of the bile secretion],
  [4.23 \[3.77, 4.8\]],
  [mmol\/l],
  [\[0.01, 30\]],
  [yes],
  raw("GLC2PYR_Ki_atp"),
  [Ki ATP of the glycolysis],
  [0.341 \[0.293, 0.391\]],
  [mmol\/l],
  [\[0.15, 15\]],
  [yes],
  raw("glyc_start"),
  [glycogen (cells, start)],
  [290 \[164, UB\]],
  [mmol\/l],
  [\[20, 700\]],
  [no (UB)],
  raw("WI_k"),
  [rate constant of the recovery from the ischemic injury],
  [0.00765 \[0.00448, 0.0118\]],
  [1\/min],
  [\[0.001, 0.2\]],
  [yes],
  raw("WI_ox"),
  [suppression of the TCA cycle and the oxidative phosphorylation by the full ischemic injury],
  [0.98 \[0.753, UB\]],
  [dimensionless],
  [\[0.05, 0.98\]],
  [no (UB)],
  raw("WI_nec"),
  [rate constant of the death of cells by the full ischemic injury],
  [5.33e-05 \[4.19e-05, 6.53e-05\]],
  [1\/min],
  [\[1e-06, 0.05\]],
  [yes],
  ),
  caption: [Parameters of the fit NMP\_20261201\_114311\_\_1a3cb, the parameter set NMP\_20261201\_114311\_\_1a3cb\_0, cost 171, with their bounds in the optimization. The 95% confidence intervals are those of the profile likelihood, LB and UB an interval which is open towards the lower or the upper bound, and the Wald intervals of the Fisher information for a parameter without a profile. Identifiable is the classification of the profile: yes, no (LB) or no (UB) if the profile does not reach the threshold towards the lower or the upper bound, no if it reaches it on neither side, structural if it is flat.],
) <tab:parameters:NMP_20261201_114311__1a3cb>

== Data

#figure(
  table(
  columns: 5,
  align: (left, right, right, right, right,),
  table.header([Study], [Training], [Validation], [Outlier], [Total]),
  [FlowRate],
  [70 (300)],
  [-],
  [-],
  [70 (300)],
  [OxygenUptake],
  [24 (80)],
  [-],
  [-],
  [24 (80)],
  [DonorGroups],
  [24 (118)],
  [-],
  [-],
  [24 (118)],
  [Total],
  [118 (498)],
  [-],
  [-],
  [118 (498)],
  ),
  caption: [Data of the fit NMP\_20261201\_114311\_\_1a3cb: the number of fit mappings and, in parentheses, of data points per study and kind. The training data enters the cost, the validation data and the outliers are evaluated only.],
) <tab:data:NMP_20261201_114311__1a3cb>

== Goodness of fit

#figure(
  table(
  columns: 11,
  align: (left, right, right, right, right, right, right, right, right, right, right,),
  table.header([Kind], [n], [cost], [MSE], [RMSE], [NRMSE], [RMSE\_w], [R²], [2-fold \[%\]], [AIC], [BIC]),
  [training],
  [498],
  [171],
  [1.33e+03],
  [36.5],
  [0.488],
  [0.829],
  [0.959],
  [84.5],
  [3653.6],
  [3801.0],
  ),
  caption: [Goodness of fit of the fit NMP\_20261201\_114311\_\_1a3cb per kind of data, the parameter set NMP\_20261201\_114311\_\_1a3cb\_0. The cost is defined on the training data only, 2-fold is the percentage of the data points with a positive value and prediction whose prediction is within twofold of the data.],
) <tab:metrics:NMP_20261201_114311__1a3cb>

== Figures

#figure(
  image("plots/goodness_of_fit.svg", width: 100%),
  caption: [Prediction against the measured data points, per kind of fit mapping, with the agreement of the training data, the lines of twofold and the metrics of the panel, fit NMP\_20261201\_114311\_\_1a3cb. Within twofold of the data are 403 of the 477 training data points (84.5%); only the data points with a positive value and prediction are counted. Prediction against measurement, one point per data point, with a panel per kind of fit mapping. The points scatter around the diagonal when the model describes the data; a systematic deviation from it is a systematic error of the model. The band is the agreement of the training data, i.e. the same band the Bland-Altman plot draws, here as lines parallel to the diagonal. The dark red dotted lines are twofold, prediction \= 2 x measurement and prediction \= measurement \/ 2; the caption states the points between them of every kind. A point which is zero or negative is not drawn on the logarithmic axes and not counted, the title of a panel then states the points drawn of all. The validation panel shows how the fit describes data it was not fitted on, the outlier panel the data the fit dropped. The box of a panel carries its R², its normalized RMSE, the RMSE of the residuals of the cost, its fold errors GMFE and AFE and the percentages of its points within twofold and within two standard deviations of the data.],
) <fig:goodness_of_fit:NMP_20261201_114311__1a3cb>

#figure(
  image("plots/bland_altman.svg", width: 100%),
  caption: [Agreement of prediction and measurement as a ratio, per kind of fit mapping, with the agreement of the training data and the agreement of the panel, fit NMP\_20261201\_114311\_\_1a3cb. The ratio of prediction and measurement over the geometric mean of the two, i.e. the goodness of fit with the diagonal turned into the horizontal. The band is the same, the bias and the limits of agreement #raw("bias ± 1.96 SD") of the training data as fold factors. A bias away from 1 is a systematic over- or underprediction, wide limits are a large scatter, and a trend over the mean is a model which describes the large or the small values better. The box of a panel carries the bias and the SD of its own points as fold factors and the share of them inside the limits of agreement of the training data.],
) <fig:bland_altman:NMP_20261201_114311__1a3cb>

#figure(
  image("plots/profiles.svg", width: 100%),
  caption: [Profile likelihood of every parameter: the cost with the parameter fixed and the other parameters optimized, the threshold of the confidence level and the confidence interval, fit NMP\_20261201\_114311\_\_1a3cb. One profile per parameter. A profile which crosses the dashed threshold on both sides gives a finite confidence interval; one which stays below it up to a bound is practically non-identifiable; a flat profile is structurally non-identifiable, the parameter is compensated by the others.],
) <fig:profiles:NMP_20261201_114311__1a3cb>

== Provenance

#figure(
  table(
  columns: 2,
  align: (left, left,),
  table.header([Item], [Value]),
  [Fit],
  raw("NMP_20261201_114311__1a3cb"),
  [Created],
  [2026-12-01 10:43:32 UTC],
  [Seed],
  [1234],
  [Python],
  [3.14.10],
  [sbmlsim],
  [0.60.0],
  [libRoadRunner],
  [2.12.0.dev724],
  [SciPy],
  [1.18.1],
  [NumPy],
  [2.5.5],
  [sbmlsim-core],
  [0.54.0],
  [Repository],
  raw("/home/mkoenig/git/pkdb_models-mp-a"),
  [Commit],
  raw("d1d9246f3147ff70316bd39225cd81ed7b4f6acf"),
  [Uncommitted changes],
  [yes],
  ),
  caption: [Provenance of the fit NMP\_20261201\_114311\_\_1a3cb: the versions it ran with and the revision of its models and data; the SHA-256 checksums of the models and data are listed in #ref(<tab:checksums:NMP_20261201_114311__1a3cb>).],
) <tab:provenance:NMP_20261201_114311__1a3cb>

#bibliography("references.bib", style: "references.csl")
