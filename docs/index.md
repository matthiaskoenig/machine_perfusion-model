# Rat liver in normothermic machine perfusion: a zonated model of function and injury

[![DOI](https://zenodo.org/badge/DOI/10.5281/zenodo.24763323.svg)](https://doi.org/10.5281/zenodo.24763323)
[![Release](https://img.shields.io/github/v/release/matthiaskoenig/machine_perfusion-model)](https://github.com/matthiaskoenig/machine_perfusion-model/releases)
[![Documentation](https://github.com/matthiaskoenig/machine_perfusion-model/actions/workflows/docs.yml/badge.svg)](https://matthiaskoenig.github.io/machine_perfusion-model/)
[![CI](https://github.com/matthiaskoenig/machine_perfusion-model/actions/workflows/ci.yml/badge.svg)](https://github.com/matthiaskoenig/machine_perfusion-model/actions/workflows/ci.yml)
[![Docker](https://img.shields.io/docker/v/matthiaskoenig/machine_perfusion?sort=semver&label=docker)](https://hub.docker.com/r/matthiaskoenig/machine_perfusion)
[![Python](https://img.shields.io/badge/python-3.14%20%7C%203.15-blue)](https://www.python.org)
[![Code license: MIT](https://img.shields.io/badge/code%20license-MIT-blue)](https://opensource.org/license/MIT)
[![Model license: CC BY-SA 4.0](https://img.shields.io/badge/model%20license-CC%20BY--SA%204.0-lightgrey)](https://creativecommons.org/licenses/by-sa/4.0/)
[![Data license: CC BY 4.0](https://img.shields.io/badge/data%20license-CC%20BY%204.0-lightgrey)](https://creativecommons.org/licenses/by/4.0/)

This repository provides the model of the rat liver in normothermic machine perfusion, a zonated liver of function and injury in the perfusion circuit of the NMP flow study.

The model as an app, simulated in your browser. [Open the app on its own page](app.md) for a larger view.

<iframe id="model-app" src="machine_perfusion_app.html" title="Rat liver in normothermic machine perfusion: a zonated model of function and injury, app" style="width: 100%; height: 1200px; border: 0;"></iframe>
<script>
(() => {
  const frame = document.getElementById("model-app");
  const fit = () => {
    const page = frame.contentDocument?.body;
    if (page) frame.style.height = `${page.scrollHeight}px`;
  };
  frame.addEventListener("load", () => {
    fit();
    if (frame.contentDocument) new ResizeObserver(fit).observe(frame.contentDocument.body);
  });
})();
</script>

<div id="pkf-machine_perfusion_liver-anatomy" class="pkf-figure">
<style>#pkf-machine_perfusion_liver-anatomy{display:block;max-width:1044px;margin:1.2em auto;padding:8px;background:#fff;color:#1f2a2e;border-radius:8px;font:14px/1.45 system-ui, sans-serif}#pkf-machine_perfusion_liver-anatomy > svg{width:100%;height:auto;display:block}#pkf-machine_perfusion_liver-anatomy [data-k]{cursor:help}#pkf-machine_perfusion_liver-anatomy path[data-k]:hover{filter:brightness(1.12) drop-shadow(0 0 2px #0006)}#pkf-machine_perfusion_liver-anatomy .pkf-legend{margin:4px 0 0;font-size:12.5px;color:#555}#pkf-machine_perfusion_liver-anatomy .pkf-legend a{color:#00796b}#pkf-machine_perfusion_liver-anatomy .pkf-card{position:fixed;pointer-events:none;max-width:380px;background:#fff;color:#1f2a2e;border:1px solid #d5dde0;border-radius:8px;box-shadow:0 6px 24px #0002;padding:8px 10px;font-size:12.5px;display:none;z-index:10}#pkf-machine_perfusion_liver-anatomy .pkf-card div{margin:2px 0}#pkf-machine_perfusion_liver-anatomy .pkf-card code{font-size:11.5px;color:#666}#pkf-machine_perfusion_liver-anatomy .pkf-card .b{display:inline-block;font:700 10px monospace;color:#fff;background:#6d6d6d;border-radius:3px;padding:0 4px}</style>
<svg xmlns="http://www.w3.org/2000/svg" width="1044" height="556" viewBox="0 0 1044 556" role="img" aria-labelledby="pkf-machine_perfusion_liver-anatomy-pka-title">
<title id="pkf-machine_perfusion_liver-anatomy-pka-title">rat liver in a normothermic machine perfusion</title>
<style>#pkf-machine_perfusion_liver-anatomy .pkf-t{font-family:'DejaVu Sans Mono', Menlo, Consolas, 'Liberation Mono', monospace;font-size:12px;fill:#1f2328}#pkf-machine_perfusion_liver-anatomy .pkf-s{font-size:11px}#pkf-machine_perfusion_liver-anatomy .pkf-h{font-size:16px;font-weight:700}#pkf-machine_perfusion_liver-anatomy .pkf-b{font-weight:700}#pkf-machine_perfusion_liver-anatomy .pkf-dim{fill:#57606a}#pkf-machine_perfusion_liver-anatomy .pkf-org{fill:#f6f8fa;stroke:#8c959f;stroke-width:1.2}#pkf-machine_perfusion_liver-anatomy .pkf-ven{fill:#dbe7fb;stroke:#4269d0;stroke-width:1.2}#pkf-machine_perfusion_liver-anatomy .pkf-art{fill:#fbe0e0;stroke:#d0413e;stroke-width:1.2}#pkf-machine_perfusion_liver-anatomy .pkf-por{fill:#efe3fa;stroke:#8a4fc0;stroke-width:1.2}#pkf-machine_perfusion_liver-anatomy .pkf-lum{fill:#fff7e0;stroke:#b7891d;stroke-width:1.2}#pkf-machine_perfusion_liver-anatomy .pkf-seg{fill:#ffffff;stroke:#b7891d;stroke-width:1}#pkf-machine_perfusion_liver-anatomy .pkf-line{stroke:#57606a;stroke-width:1.4;fill:none}</style>
<defs>
<marker id="pkf-machine_perfusion_liver-anatomy-pkf-arrow" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path d="M0,0 L10,5 L0,10 z" fill="#57606a"/></marker>
<marker id="pkf-machine_perfusion_liver-anatomy-pka-flow" viewBox="0 0 10 10" refX="9" refY="5" markerUnits="userSpaceOnUse" markerWidth="11" markerHeight="11" orient="auto-start-reverse"><path d="M0,0 L10,5 L0,10 z" fill="#8c959f"/></marker>
<marker id="pkf-machine_perfusion_liver-anatomy-pka-gas" viewBox="0 0 10 10" refX="9" refY="5" markerUnits="userSpaceOnUse" markerWidth="8" markerHeight="8" orient="auto-start-reverse"><path d="M0,0 L10,5 L0,10 z" fill="#8c959f"/></marker>
<marker id="pkf-machine_perfusion_liver-anatomy-pka-medium" viewBox="0 0 10 10" refX="9" refY="5" markerUnits="userSpaceOnUse" markerWidth="8" markerHeight="8" orient="auto-start-reverse"><path d="M0,0 L10,5 L0,10 z" fill="#8c959f"/></marker>
<marker id="pkf-machine_perfusion_liver-anatomy-pka-3f8f55" viewBox="0 0 10 10" refX="9" refY="5" markerUnits="userSpaceOnUse" markerWidth="9" markerHeight="9" orient="auto-start-reverse"><path d="M0,0 L10,5 L0,10 z" fill="#3f8f55"/></marker>
<marker id="pkf-machine_perfusion_liver-anatomy-pka-c7a200" viewBox="0 0 10 10" refX="9" refY="5" markerUnits="userSpaceOnUse" markerWidth="9" markerHeight="9" orient="auto-start-reverse"><path d="M0,0 L10,5 L0,10 z" fill="#c7a200"/></marker>
</defs>
<rect x="0" y="0" width="1044" height="556" fill="#ffffff"/>
<text class="pkf-t pkf-h" x="16" y="32" data-size="16">rat liver in a normothermic machine perfusion</text>
<text class="pkf-t pkf-dim" x="16" y="54" data-size="12">machine perfusion model machine_perfusion_liver: rat liver li in its circuit</text>
<g class="pka-organ" data-k="li">
<path d="M590.97,190.71 555.08,185.79 534.29,184.45 505.44,184.67 492.70,186.24 486.88,187.91 480.40,191.60 470.89,200.10 463.63,208.93 458.48,217.54 455.69,224.14 452.78,235.43 452.00,243.70 453.68,285.07 456.14,314.02 459.60,333.81 461.95,340.63 464.75,344.66 466.98,345.55 474.14,345.11 488.56,340.52 508.68,330.68 551.61,306.42 570.62,298.26 596.22,285.40 606.84,281.38 622.39,272.21 636.02,267.29 664.53,259.02 677.73,253.76 713.84,233.30 720.10,227.16 722.00,222.12 721.55,215.86 720.88,214.07 717.98,211.06 707.24,206.02 692.48,202.00 646.53,193.06 625.40,191.49Z" fill="#9a5038" stroke="#3a3a3a" stroke-width="1.2" stroke-linejoin="round"/>
</g>
<g class="pka-res" data-k="reservoir">
<rect style="fill:#e3edf6;stroke:none" x="327" y="358" width="70" height="72" rx="4"/>
<path d="M327,340 V424 Q327,430 333,430 H391 Q397,430 397,424 V340" fill="none" stroke="#3a3a3a" stroke-width="1.6"/>
<text class="pkf-t pkf-s pkf-dim" x="335" y="420" data-size="11">480 ml</text>
</g>
<g class="pka-medium" data-k="medium">
<line x1="345" y1="464" x2="345" y2="432" stroke="#8c959f" stroke-width="2" stroke-dasharray="4 3" marker-end="url(#pkf-machine_perfusion_liver-anatomy-pka-medium)"/>
<line x1="379" y1="432" x2="379" y2="464" stroke="#8c959f" stroke-width="2" stroke-dasharray="4 3" marker-end="url(#pkf-machine_perfusion_liver-anatomy-pka-medium)"/>
<text class="pkf-t pkf-s pkf-dim" x="319" y="478" data-size="11">medium change</text>
</g>
<g class="pka-pump" data-k="pump">
<polyline points="362,366 362,259" fill="none" stroke="#8c959f" stroke-width="3" stroke-linejoin="round" marker-end="url(#pkf-machine_perfusion_liver-anatomy-pka-flow)"/>
<circle cx="362.0" cy="245.0" r="14.0" fill="#fff" stroke="#8a8f93" stroke-width="1.3"/><circle cx="362.0" cy="245.0" r="8.4" fill="#dbdbdb" stroke="#3a3a3a" stroke-width="1"/><path d="M358.2,239.1 L368.7,245.0 L358.2,250.9 Z" fill="#a3a3a3" stroke="#3a3a3a" stroke-width="0.8"/>
</g>
<g class="pka-gas" data-k="gas">
<line x1="354" y1="86" x2="354" y2="114" stroke="#8c959f" stroke-width="1.6" marker-end="url(#pkf-machine_perfusion_liver-anatomy-pka-gas)"/>
<line x1="370" y1="114" x2="370" y2="86" stroke="#8c959f" stroke-width="1.6" marker-end="url(#pkf-machine_perfusion_liver-anatomy-pka-gas)"/>
<text class="pkf-t pkf-s pkf-dim" x="334.4" y="102" data-size="11">O2</text>
<text class="pkf-t pkf-s pkf-dim" x="376" y="102" data-size="11">CO2</text>
</g>
<g class="pka-inflow" data-k="inflow">
<polyline points="362,231 362,144" fill="none" stroke="#8c959f" stroke-width="3" stroke-linejoin="round" marker-end="url(#pkf-machine_perfusion_liver-anatomy-pka-flow)"/>
<circle cx="362.0" cy="130.0" r="14.0" fill="#fff" stroke="#8a8f93" stroke-width="1.3"/><rect x="354.2" y="124.7" width="15.7" height="10.6" rx="1.5" fill="#dbdbdb" stroke="#3a3a3a" stroke-width="1"/><path d="M356.2,127.3 h11.7" stroke="#3a3a3a" stroke-width="0.7"/><path d="M356.2,130.0 h11.7" stroke="#3a3a3a" stroke-width="0.7"/><path d="M356.2,132.7 h11.7" stroke="#3a3a3a" stroke-width="0.7"/>
<polyline points="376,130 534.3,130 534.3,184.4 534.3,184.4" fill="none" stroke="#8c959f" stroke-width="3" stroke-linejoin="round" marker-end="url(#pkf-machine_perfusion_liver-anatomy-pka-flow)"/>
<text class="pkf-t pkf-s pkf-dim" x="388" y="123" data-size="11">inflow tubing 10 ml</text>
<text class="pkf-t pkf-s pkf-dim" x="453.3" y="161.2" data-size="11">portal vein</text>
</g>
<g class="pka-outflow" data-k="outflow">
<polyline points="508.7,330.7 508.7,330.7 508.7,405 397,405" fill="none" stroke="#8c959f" stroke-width="3" stroke-linejoin="round" marker-end="url(#pkf-machine_perfusion_liver-anatomy-pka-flow)"/>
<text class="pkf-t pkf-s pkf-dim" x="420.8" y="371.8" data-size="11">hepatic vein</text>
<text class="pkf-t pkf-s pkf-dim" x="407" y="422" data-size="11">outflow tubing 10 ml</text>
</g>
<g class="pka-sink" data-k="bile">
<polyline points="606.8,281.4 606.8,404" fill="none" stroke="#3f8f55" stroke-width="2" stroke-linejoin="round" marker-end="url(#pkf-machine_perfusion_liver-anatomy-pka-3f8f55)"/>
<rect style="fill:#e8f3eb;stroke:none" x="588.8" y="400" width="36" height="32" rx="3"/>
<path d="M588.8,388 V432 H624.8 V388" fill="none" stroke="#3a3a3a" stroke-width="1.4"/>
</g>
<g class="pka-label" data-k="inflow">
<circle cx="254.0" cy="134.0" r="12.0" fill="#fff" stroke="#8a8f93" stroke-width="1.3"/><rect x="247.3" y="129.4" width="13.4" height="9.1" rx="1.5" fill="#dbdbdb" stroke="#3a3a3a" stroke-width="1"/><path d="M249.3,131.7 h9.4" stroke="#3a3a3a" stroke-width="0.7"/><path d="M249.3,134.0 h9.4" stroke="#3a3a3a" stroke-width="0.7"/><path d="M249.3,136.3 h9.4" stroke="#3a3a3a" stroke-width="0.7"/>
<text class="pkf-t pkf-b" x="161.6" y="137.2" data-size="12">oxygenator</text>
<text class="pkf-t pkf-s pkf-dim" x="38.2" y="154.8" data-size="11">O2 in towards 50 kPa, CO2 out</text>
<text class="pkf-t pkf-s pkf-dim" x="120.1" y="172.8" data-size="11">towards 5.066 kPa</text>
<g data-k="sub:o2">
<rect style="fill:#efb118;fill-opacity:.28;stroke:#efb118;stroke-width:1.2" x="176.9" y="179" width="23.6" height="16" rx="4"/>
<text class="pkf-t pkf-s" x="181.9" y="190.8" data-size="11">o2</text>
</g>
<g data-k="sub:co2">
<rect style="fill:#6cc5b0;fill-opacity:.28;stroke:#6cc5b0;stroke-width:1.2" x="205.5" y="179" width="30.5" height="16" rx="4"/>
<text class="pkf-t pkf-s" x="210.5" y="190.8" data-size="11">co2</text>
</g>
</g>
<path d="M348,130 L284,134 L270,134" fill="none" stroke="#444" stroke-width="0.8"/><circle cx="348" cy="130" r="2.4" fill="#fff" stroke="#222" stroke-width="1"/>
<g class="pka-label" data-k="pump">
<circle cx="254.0" cy="249.0" r="12.0" fill="#fff" stroke="#8a8f93" stroke-width="1.3"/><circle cx="254.0" cy="249.0" r="7.2" fill="#dbdbdb" stroke="#3a3a3a" stroke-width="1"/><path d="M250.8,244.0 L259.8,249.0 L250.8,254.0 Z" fill="#a3a3a3" stroke="#3a3a3a" stroke-width="0.8"/>
<text class="pkf-t pkf-b" x="206.2" y="252.2" data-size="12">pump</text>
<text class="pkf-t pkf-s pkf-dim" x="181.4" y="269.9" data-size="11">3 ml/min</text>
</g>
<path d="M348,245 L284,249 L270,249" fill="none" stroke="#444" stroke-width="0.8"/><circle cx="348" cy="245" r="2.4" fill="#fff" stroke="#222" stroke-width="1"/>
<g class="pka-label" data-k="reservoir">
<circle cx="254.0" cy="374.0" r="12.0" fill="#fff" stroke="#8a8f93" stroke-width="1.3"/><rect x="249.0" y="372.3" width="10.1" height="7.5" fill="#dbdbdb"/><path d="M249.0,368.2 V379.8 H259.0 V368.2" fill="none" stroke="#3a3a3a" stroke-width="1"/>
<text class="pkf-t pkf-b" x="169" y="377.2" data-size="12">reservoir</text>
<text class="pkf-t pkf-s pkf-dim" x="106.4" y="394.9" data-size="11">480 ml of perfusate</text>
<g data-k="sub:glc">
<rect style="fill:#4269d0;fill-opacity:.28;stroke:#4269d0;stroke-width:1.2" x="20.1" y="401" width="30.5" height="16" rx="4"/>
<text class="pkf-t pkf-s" x="25.1" y="412.9" data-size="11">glc</text>
</g>
<g data-k="sub:o2">
<rect style="fill:#efb118;fill-opacity:.28;stroke:#efb118;stroke-width:1.2" x="55.5" y="401" width="23.6" height="16" rx="4"/>
<text class="pkf-t pkf-s" x="60.5" y="412.9" data-size="11">o2</text>
</g>
<g data-k="sub:lac">
<rect style="fill:#ff725c;fill-opacity:.28;stroke:#ff725c;stroke-width:1.2" x="84.2" y="401" width="30.5" height="16" rx="4"/>
<text class="pkf-t pkf-s" x="89.2" y="412.9" data-size="11">lac</text>
</g>
<g data-k="sub:co2">
<rect style="fill:#6cc5b0;fill-opacity:.28;stroke:#6cc5b0;stroke-width:1.2" x="119.6" y="401" width="30.5" height="16" rx="4"/>
<text class="pkf-t pkf-s" x="124.6" y="412.9" data-size="11">co2</text>
</g>
<g data-k="sub:hco3">
<rect style="fill:#3ca951;fill-opacity:.28;stroke:#3ca951;stroke-width:1.2" x="155.1" y="401" width="37.3" height="16" rx="4"/>
<text class="pkf-t pkf-s" x="160.1" y="412.9" data-size="11">hco3</text>
</g>
<g data-k="sub:h">
<rect style="fill:#ff8ab7;fill-opacity:.28;stroke:#ff8ab7;stroke-width:1.2" x="197.4" y="401" width="16.8" height="16" rx="4"/>
<text class="pkf-t pkf-s" x="202.4" y="412.9" data-size="11">h</text>
</g>
<g data-k="sub:k">
<rect style="fill:#a463f2;fill-opacity:.28;stroke:#a463f2;stroke-width:1.2" x="219.2" y="401" width="16.8" height="16" rx="4"/>
<text class="pkf-t pkf-s" x="224.2" y="412.9" data-size="11">k</text>
</g>
<g data-k="sub:alt">
<rect style="fill:#97bbf5;fill-opacity:.28;stroke:#97bbf5;stroke-width:1.2" x="50.1" y="419" width="30.5" height="16" rx="4"/>
<text class="pkf-t pkf-s" x="55.1" y="430.9" data-size="11">alt</text>
</g>
<g data-k="sub:ast">
<rect style="fill:#9c6b4e;fill-opacity:.28;stroke:#9c6b4e;stroke-width:1.2" x="85.5" y="419" width="30.5" height="16" rx="4"/>
<text class="pkf-t pkf-s" x="90.5" y="430.9" data-size="11">ast</text>
</g>
<g data-k="sub:ldh">
<rect style="fill:#9498a0;fill-opacity:.28;stroke:#9498a0;stroke-width:1.2" x="121" y="419" width="30.5" height="16" rx="4"/>
<text class="pkf-t pkf-s" x="126" y="430.9" data-size="11">ldh</text>
</g>
<g data-k="sub:damp">
<rect style="fill:#17becf;fill-opacity:.28;stroke:#17becf;stroke-width:1.2" x="156.4" y="419" width="37.3" height="16" rx="4"/>
<text class="pkf-t pkf-s" x="161.4" y="430.9" data-size="11">damp</text>
</g>
<g data-k="sub:hbo2">
<rect style="fill:#bcbd22;fill-opacity:.28;stroke:#bcbd22;stroke-width:1.2" x="198.7" y="419" width="37.3" height="16" rx="4"/>
<text class="pkf-t pkf-s" x="203.7" y="430.9" data-size="11">hbo2</text>
</g>
<g data-k="sub:tca">
<rect style="fill:#393b79;fill-opacity:.28;stroke:#393b79;stroke-width:1.2" x="205.5" y="437" width="30.5" height="16" rx="4"/>
<text class="pkf-t pkf-s" x="210.5" y="448.9" data-size="11">tca</text>
</g>
</g>
<path d="M327,370 L284,374 L270,374" fill="none" stroke="#444" stroke-width="0.8"/><circle cx="327" cy="370" r="2.4" fill="#fff" stroke="#222" stroke-width="1"/>
<g class="pka-label" data-k="temperature">
<circle cx="254.0" cy="482.0" r="12.0" fill="#fff" stroke="#8a8f93" stroke-width="1.3"/><rect x="252.4" y="475.0" width="3.2" height="12.0" rx="1.6" fill="#dbdbdb" stroke="#3a3a3a" stroke-width="0.9"/><circle cx="254.0" cy="488.0" r="2.9" fill="#a3a3a3" stroke="#3a3a3a" stroke-width="0.9"/>
<text class="pkf-t pkf-b" x="109.5" y="485.2" data-size="12">temperature 37 °C</text>
<text class="pkf-t pkf-s pkf-dim" x="106.4" y="502.9" data-size="11">rates scaled by f_T</text>
</g>
<g class="pka-label" data-k="li">
<circle cx="790.0" cy="234.7" r="12.0" fill="#fff" stroke="#8a8f93" stroke-width="1.3"/><svg x="782.6" y="227.2" width="14.9" height="14.9" viewBox="40.79 55.71 26.08 16.34" preserveAspectRatio="xMidYMid meet"><path d="M54.19,57.24 50.98,56.80 49.12,56.68 46.54,56.70 45.40,56.84 44.88,56.99 44.30,57.32 43.45,58.08 42.80,58.87 42.34,59.64 42.09,60.23 41.83,61.24 41.76,61.98 41.91,65.68 42.13,68.27 42.44,70.04 42.65,70.65 42.90,71.01 43.10,71.09 43.74,71.05 45.03,70.64 46.83,69.76 50.67,67.59 52.37,66.86 54.66,65.71 55.61,65.35 57.00,64.53 58.22,64.09 60.77,63.35 61.95,62.88 65.18,61.05 65.74,60.50 65.91,60.05 65.87,59.49 65.81,59.33 65.55,59.06 64.59,58.61 63.27,58.25 59.16,57.45 57.27,57.31Z" fill="#6b6b6b" stroke="#3a3a3a" stroke-width="1.461" fill-rule="evenodd"/></svg>
<text class="pkf-t pkf-b" x="808" y="237.9" data-size="12">liver li</text>
<text class="pkf-t pkf-s pkf-dim" x="808" y="255.5" data-size="11">7.229 g, 20 zones, from the</text>
<text class="pkf-t pkf-s pkf-dim" x="808" y="273.5" data-size="11">portal vein to the hepatic vein</text>
<g data-k="sub:glc">
<rect style="fill:#4269d0;fill-opacity:.28;stroke:#4269d0;stroke-width:1.2" x="808" y="279.7" width="30.5" height="16" rx="4"/>
<text class="pkf-t pkf-s" x="813" y="291.5" data-size="11">glc</text>
</g>
<g data-k="sub:o2">
<rect style="fill:#efb118;fill-opacity:.28;stroke:#efb118;stroke-width:1.2" x="843.5" y="279.7" width="23.6" height="16" rx="4"/>
<text class="pkf-t pkf-s" x="848.5" y="291.5" data-size="11">o2</text>
</g>
<g data-k="sub:lac">
<rect style="fill:#ff725c;fill-opacity:.28;stroke:#ff725c;stroke-width:1.2" x="872.1" y="279.7" width="30.5" height="16" rx="4"/>
<text class="pkf-t pkf-s" x="877.1" y="291.5" data-size="11">lac</text>
</g>
<g data-k="sub:co2">
<rect style="fill:#ffffff;stroke:#6cc5b0;stroke-width:1.2;stroke-dasharray:3 2" x="907.6" y="279.7" width="30.5" height="16" rx="4"/>
<text class="pkf-t pkf-s" x="912.6" y="291.5" data-size="11">co2</text>
</g>
<g data-k="sub:hco3">
<rect style="fill:#ffffff;stroke:#3ca951;stroke-width:1.2;stroke-dasharray:3 2" x="943" y="279.7" width="37.3" height="16" rx="4"/>
<text class="pkf-t pkf-s" x="948" y="291.5" data-size="11">hco3</text>
</g>
<g data-k="sub:h">
<rect style="fill:#ffffff;stroke:#ff8ab7;stroke-width:1.2;stroke-dasharray:3 2" x="985.3" y="279.7" width="16.8" height="16" rx="4"/>
<text class="pkf-t pkf-s" x="990.3" y="291.5" data-size="11">h</text>
</g>
<g data-k="sub:k">
<rect style="fill:#a463f2;fill-opacity:.28;stroke:#a463f2;stroke-width:1.2" x="1007.1" y="279.7" width="16.8" height="16" rx="4"/>
<text class="pkf-t pkf-s" x="1012.1" y="291.5" data-size="11">k</text>
</g>
<g data-k="sub:alt">
<rect style="fill:#97bbf5;fill-opacity:.28;stroke:#97bbf5;stroke-width:1.2" x="808" y="297.7" width="30.5" height="16" rx="4"/>
<text class="pkf-t pkf-s" x="813" y="309.5" data-size="11">alt</text>
</g>
<g data-k="sub:ast">
<rect style="fill:#9c6b4e;fill-opacity:.28;stroke:#9c6b4e;stroke-width:1.2" x="843.5" y="297.7" width="30.5" height="16" rx="4"/>
<text class="pkf-t pkf-s" x="848.5" y="309.5" data-size="11">ast</text>
</g>
<g data-k="sub:ldh">
<rect style="fill:#9498a0;fill-opacity:.28;stroke:#9498a0;stroke-width:1.2" x="878.9" y="297.7" width="30.5" height="16" rx="4"/>
<text class="pkf-t pkf-s" x="883.9" y="309.5" data-size="11">ldh</text>
</g>
<g data-k="sub:damp">
<rect style="fill:#ffffff;stroke:#17becf;stroke-width:1.2;stroke-dasharray:3 2" x="914.4" y="297.7" width="37.3" height="16" rx="4"/>
<text class="pkf-t pkf-s" x="919.4" y="309.5" data-size="11">damp</text>
</g>
<g data-k="sub:hbo2">
<rect style="fill:#ffffff;stroke:#bcbd22;stroke-width:1.2;stroke-dasharray:3 2" x="956.7" y="297.7" width="37.3" height="16" rx="4"/>
<text class="pkf-t pkf-s" x="961.7" y="309.5" data-size="11">hbo2</text>
</g>
<g data-k="sub:tca">
<rect style="fill:#ffffff;stroke:#393b79;stroke-width:1.2;stroke-dasharray:3 2" x="808" y="315.7" width="30.5" height="16" rx="4"/>
<text class="pkf-t pkf-s" x="813" y="327.5" data-size="11">tca</text>
</g>
<text class="pkf-t pkf-s pkf-dim" x="808" y="349.5" data-size="11">sinusoid, 20 zones</text>
<g class="pkf-zone" data-k="zone:z1">
<rect style="fill:rgb(246,246,246);stroke:#8c959f;stroke-width:1" x="808" y="354.7" width="11" height="16" rx="0"/>
</g>
<g class="pkf-zone" data-k="zone:z2">
<rect style="fill:rgb(244,244,244);stroke:#8c959f;stroke-width:1" x="819" y="354.7" width="11" height="16" rx="0"/>
</g>
<g class="pkf-zone" data-k="zone:z3">
<rect style="fill:rgb(242,242,242);stroke:#8c959f;stroke-width:1" x="830" y="354.7" width="11" height="16" rx="0"/>
</g>
<g class="pkf-zone" data-k="zone:z4">
<rect style="fill:rgb(240,240,240);stroke:#8c959f;stroke-width:1" x="841" y="354.7" width="11" height="16" rx="0"/>
</g>
<g class="pkf-zone" data-k="zone:z5">
<rect style="fill:rgb(238,238,238);stroke:#8c959f;stroke-width:1" x="852" y="354.7" width="11" height="16" rx="0"/>
</g>
<g class="pkf-zone" data-k="zone:z6">
<rect style="fill:rgb(235,235,235);stroke:#8c959f;stroke-width:1" x="863" y="354.7" width="11" height="16" rx="0"/>
</g>
<g class="pkf-zone" data-k="zone:z7">
<rect style="fill:rgb(233,233,233);stroke:#8c959f;stroke-width:1" x="874" y="354.7" width="11" height="16" rx="0"/>
</g>
<g class="pkf-zone" data-k="zone:z8">
<rect style="fill:rgb(231,231,231);stroke:#8c959f;stroke-width:1" x="885" y="354.7" width="11" height="16" rx="0"/>
</g>
<g class="pkf-zone" data-k="zone:z9">
<rect style="fill:rgb(229,229,229);stroke:#8c959f;stroke-width:1" x="896" y="354.7" width="11" height="16" rx="0"/>
</g>
<g class="pkf-zone" data-k="zone:z10">
<rect style="fill:rgb(227,227,227);stroke:#8c959f;stroke-width:1" x="907" y="354.7" width="11" height="16" rx="0"/>
</g>
<g class="pkf-zone" data-k="zone:z11">
<rect style="fill:rgb(225,225,225);stroke:#8c959f;stroke-width:1" x="918" y="354.7" width="11" height="16" rx="0"/>
</g>
<g class="pkf-zone" data-k="zone:z12">
<rect style="fill:rgb(223,223,223);stroke:#8c959f;stroke-width:1" x="929" y="354.7" width="11" height="16" rx="0"/>
</g>
<g class="pkf-zone" data-k="zone:z13">
<rect style="fill:rgb(221,221,221);stroke:#8c959f;stroke-width:1" x="940" y="354.7" width="11" height="16" rx="0"/>
</g>
<g class="pkf-zone" data-k="zone:z14">
<rect style="fill:rgb(219,219,219);stroke:#8c959f;stroke-width:1" x="951" y="354.7" width="11" height="16" rx="0"/>
</g>
<g class="pkf-zone" data-k="zone:z15">
<rect style="fill:rgb(217,217,217);stroke:#8c959f;stroke-width:1" x="962" y="354.7" width="11" height="16" rx="0"/>
</g>
<g class="pkf-zone" data-k="zone:z16">
<rect style="fill:rgb(214,214,214);stroke:#8c959f;stroke-width:1" x="973" y="354.7" width="11" height="16" rx="0"/>
</g>
<g class="pkf-zone" data-k="zone:z17">
<rect style="fill:rgb(212,212,212);stroke:#8c959f;stroke-width:1" x="984" y="354.7" width="11" height="16" rx="0"/>
</g>
<g class="pkf-zone" data-k="zone:z18">
<rect style="fill:rgb(210,210,210);stroke:#8c959f;stroke-width:1" x="995" y="354.7" width="11" height="16" rx="0"/>
</g>
<g class="pkf-zone" data-k="zone:z19">
<rect style="fill:rgb(208,208,208);stroke:#8c959f;stroke-width:1" x="1006" y="354.7" width="11" height="16" rx="0"/>
</g>
<g class="pkf-zone" data-k="zone:z20">
<rect style="fill:rgb(206,206,206);stroke:#8c959f;stroke-width:1" x="1017" y="354.7" width="11" height="16" rx="0"/>
</g>
<text class="pkf-t pkf-s pkf-dim" x="808" y="387.5" data-size="11">periportal z1</text>
<text class="pkf-t pkf-s pkf-dim" x="925.7" y="387.5" data-size="11">z20 pericentral</text>
<line class="pkf-line" x1="902.7" y1="383.7" x2="919.7" y2="383.7" marker-end="url(#pkf-machine_perfusion_liver-anatomy-pkf-arrow)"/>
</g>
<path d="M713.8,233.3 L760,234.7 L774,234.7" fill="none" stroke="#444" stroke-width="0.8"/><circle cx="713.8" cy="233.3" r="2.4" fill="#fff" stroke="#222" stroke-width="1"/>
<g class="pka-label" data-k="bile">
<circle cx="790.0" cy="416.7" r="12.0" fill="#fff" stroke="#8a8f93" stroke-width="1.3"/><path transform="translate(790.0,416.7) scale(1.091)" d="M0,-6.5 C3,-2.5 4.4,0.5 4.4,2.2 A4.4,4.4 0 0 1 -4.4,2.2 C-4.4,0.5 -3,-2.5 0,-6.5z" fill="#a3a3a3" stroke="#3a3a3a" stroke-width="0.8"/>
<text class="pkf-t pkf-b" x="808" y="419.9" data-size="12">bile</text>
<text class="pkf-t pkf-s pkf-dim" x="808" y="437.5" data-size="11">secreted in every zone</text>
</g>
<path d="M624.8,410 L760,416.7 L774,416.7" fill="none" stroke="#444" stroke-width="0.8"/><circle cx="624.8" cy="410" r="2.4" fill="#fff" stroke="#222" stroke-width="1"/>
<text class="pkf-t pkf-b" x="16" y="535.2" data-size="12">key</text>
<path d="M45.8,531 h22" stroke="#8c959f" stroke-width="3"/>
<text class="pkf-t" x="73.8" y="535.2" data-size="12">perfusate</text>
<path d="M158.7,531 h22" stroke="#3f8f55" stroke-width="3"/>
<text class="pkf-t" x="186.7" y="535.2" data-size="12">bile</text>
<path d="M234.5,531 h22" stroke="#8c959f" stroke-width="3" stroke-dasharray="4 3"/>
<text class="pkf-t" x="262.5" y="535.2" data-size="12">medium change</text>
<rect style="fill:#57606a;fill-opacity:.28;stroke:#57606a;stroke-width:1.2" x="377.2" y="523" width="16.8" height="16" rx="4"/>
<text class="pkf-t pkf-s" x="382.2" y="534.9" data-size="11">q</text>
<text class="pkf-t" x="400" y="535.2" data-size="12">in the perfusate and the cells</text>
<rect style="fill:#ffffff;stroke:#57606a;stroke-width:1.2;stroke-dasharray:3 2" x="641.2" y="523" width="16.8" height="16" rx="4"/>
<text class="pkf-t pkf-s" x="646.2" y="534.9" data-size="11">q</text>
<text class="pkf-t" x="664" y="535.2" data-size="12">in the perfusate only</text>
</svg>
<p class="pkf-legend">Hover the organ, its zones, the apparatus, the labels and the chips for details.<br>Created with <a href="https://github.com/matthiaskoenig/pkpdsim">pkpdsim</a> 0.61.0 (<a href="https://matthiaskoenig.github.io/pkpdsim/perfusion/">machine perfusion library</a>) from the model definition; anatomy after the anatomograms of the <a href="https://www.ebi.ac.uk/gxa">Expression Atlas</a> and the <a href="https://www.proteinatlas.org">Human Protein Atlas</a> (<a href="https://github.com/ebi-gene-expression-group/anatomogram">anatomogram</a>, <a href="https://creativecommons.org/licenses/by/4.0/">CC BY 4.0</a>).</p><div class="pkf-card" role="tooltip"></div>
<script>
(() => {
const root = document.getElementById('pkf-machine_perfusion_liver-anatomy');
const CARDS = {"bile": ["\u003cb\u003ebile\u003c/b\u003e", "secreted by the hepatocytes of every zone", "observers \u003ccode\u003ebile\u003c/code\u003e (\u00b5l) and \u003ccode\u003ebile_rate\u003c/code\u003e (\u00b5l/min)"], "gas": ["\u003cb\u003esweep gas\u003c/b\u003e of the oxygenator", "O2 into the perfusate, towards 50 kPa", "CO2 out of the perfusate, towards 5.066 kPa"], "inflow": ["\u003cb\u003einflow tubing with the oxygenator\u003c/b\u003e \u003ccode\u003eV_in\u003c/code\u003e", "volume 10 ml, residence time 3.333 min", "O2 towards pO2 50 kPa (\u003ccode\u003epO2_target\u003c/code\u003e), \u003ccode\u003ek_oxy\u003c/code\u003e 35.18 1/min", "CO2 towards pCO2 5.066 kPa of the sweep gas (\u003ccode\u003epCO2_gas\u003c/code\u003e), \u003ccode\u003ek_oxy_co2\u003c/code\u003e 2 1/min"], "li": ["\u003cb\u003eliver li\u003c/b\u003e \u003ccode\u003eM_li\u003c/code\u003e", "mass 7.229 g, density 1 kg/l, volume 7.229 ml", "vascular space 21 % (1.518 ml), cells 69 % (4.988 ml)", "20 zones in series from periportal to pericentral, each 1/20 of the volumes", "the core in the cells of every zone: glucose import, oxygen import, lactate export with a proton, glycogenolysis, glycolysis, lactate dehydrogenase, ATP use, TCA cycle, oxidative phosphorylation, pentose phosphate pathway, ROS production, ROS detoxification, glutathione reductase", "released by necrosis: ALT, AST, LDH, potassium", "secretes bile"], "medium": ["\u003cb\u003emedium change\u003c/b\u003e", "an experiment replaces a fraction of the reservoir with fresh perfusate between the parts of a simulation"], "outflow": ["\u003cb\u003eoutflow tubing\u003c/b\u003e \u003ccode\u003eV_out\u003c/code\u003e", "volume 10 ml"], "pump": ["\u003cb\u003epump\u003c/b\u003e \u003ccode\u003eQ_pump\u003c/code\u003e", "flow 3 ml/min, 0.415 ml/min/g of the organ", "the total flow of the circuit; an experiment sets the flow of its group"], "reservoir": ["\u003cb\u003ereservoir\u003c/b\u003e \u003ccode\u003eV_res\u003c/code\u003e", "volume 480 ml", "the perfusate: glc, o2, lac, co2, hco3, h, k, alt, ast, ldh, damp, hbo2, tca", "a medium change of an experiment replaces a fraction of it with fresh perfusate"], "sub:alt": ["\u003cb\u003ealt\u003c/b\u003e ALT", "none fresh, released by necrosis", "at every site \u003ccode\u003ealt_\u0026lt;site\u0026gt;\u003c/code\u003e"], "sub:ast": ["\u003cb\u003east\u003c/b\u003e AST", "none fresh, released by necrosis", "at every site \u003ccode\u003east_\u0026lt;site\u0026gt;\u003c/code\u003e"], "sub:co2": ["\u003cb\u003eco2\u003c/b\u003e CO2", "fresh at the buffer equilibrium, pCO2 4.647 kPa", "at every site \u003ccode\u003eco2_\u0026lt;site\u0026gt;\u003c/code\u003e"], "sub:damp": ["\u003cb\u003edamp\u003c/b\u003e tracer damp", "inert, none fresh", "at every site \u003ccode\u003edamp_\u0026lt;site\u0026gt;\u003c/code\u003e"], "sub:glc": ["\u003cb\u003eglc\u003c/b\u003e glucose", "fresh 6.5 mM", "at every site \u003ccode\u003eglc_\u0026lt;site\u0026gt;\u003c/code\u003e"], "sub:h": ["\u003cb\u003eh\u003c/b\u003e protons", "fresh at pH 7.32", "at every site \u003ccode\u003eh_\u0026lt;site\u0026gt;\u003c/code\u003e"], "sub:hbo2": ["\u003cb\u003ehbo2\u003c/b\u003e tracer hbo2", "inert, none fresh", "at every site \u003ccode\u003ehbo2_\u0026lt;site\u0026gt;\u003c/code\u003e"], "sub:hco3": ["\u003cb\u003ehco3\u003c/b\u003e bicarbonate", "fresh 17.76 mM", "at every site \u003ccode\u003ehco3_\u0026lt;site\u0026gt;\u003c/code\u003e"], "sub:k": ["\u003cb\u003ek\u003c/b\u003e potassium", "fresh 6.11 mM, released by necrosis", "at every site \u003ccode\u003ek_\u0026lt;site\u0026gt;\u003c/code\u003e"], "sub:lac": ["\u003cb\u003elac\u003c/b\u003e lactate", "fresh 1 mM", "at every site \u003ccode\u003elac_\u0026lt;site\u0026gt;\u003c/code\u003e"], "sub:ldh": ["\u003cb\u003eldh\u003c/b\u003e LDH", "none fresh, released by necrosis", "at every site \u003ccode\u003eldh_\u0026lt;site\u0026gt;\u003c/code\u003e"], "sub:o2": ["\u003cb\u003eo2\u003c/b\u003e oxygen", "fresh at pO2 50 kPa", "at every site \u003ccode\u003eo2_\u0026lt;site\u0026gt;\u003c/code\u003e"], "sub:tca": ["\u003cb\u003etca\u003c/b\u003e tracer tca", "inert, none fresh", "at every site \u003ccode\u003etca_\u0026lt;site\u0026gt;\u003c/code\u003e"], "temperature": ["\u003cb\u003etemperature\u003c/b\u003e \u003ccode\u003eT\u003c/code\u003e 37 \u00b0C", "the rates of the core scale with the Arrhenius factor \u003ccode\u003ef_T\u003c/code\u003e, 1 at 37 \u00b0C", "the solubility of oxygen rises in the cold"], "zone:z1": ["\u003cb\u003ezone z1\u003c/b\u003e of 20, periportal", "vascular space \u003ccode\u003eV_vas_z1\u003c/code\u003e 0.0759 ml, cells \u003ccode\u003eV_cell_z1\u003c/code\u003e 0.2494 ml", "uniform: no zonal profile"], "zone:z10": ["\u003cb\u003ezone z10\u003c/b\u003e of 20, between periportal and pericentral", "vascular space \u003ccode\u003eV_vas_z10\u003c/code\u003e 0.0759 ml, cells \u003ccode\u003eV_cell_z10\u003c/code\u003e 0.2494 ml", "uniform: no zonal profile"], "zone:z11": ["\u003cb\u003ezone z11\u003c/b\u003e of 20, between periportal and pericentral", "vascular space \u003ccode\u003eV_vas_z11\u003c/code\u003e 0.0759 ml, cells \u003ccode\u003eV_cell_z11\u003c/code\u003e 0.2494 ml", "uniform: no zonal profile"], "zone:z12": ["\u003cb\u003ezone z12\u003c/b\u003e of 20, between periportal and pericentral", "vascular space \u003ccode\u003eV_vas_z12\u003c/code\u003e 0.0759 ml, cells \u003ccode\u003eV_cell_z12\u003c/code\u003e 0.2494 ml", "uniform: no zonal profile"], "zone:z13": ["\u003cb\u003ezone z13\u003c/b\u003e of 20, between periportal and pericentral", "vascular space \u003ccode\u003eV_vas_z13\u003c/code\u003e 0.0759 ml, cells \u003ccode\u003eV_cell_z13\u003c/code\u003e 0.2494 ml", "uniform: no zonal profile"], "zone:z14": ["\u003cb\u003ezone z14\u003c/b\u003e of 20, between periportal and pericentral", "vascular space \u003ccode\u003eV_vas_z14\u003c/code\u003e 0.0759 ml, cells \u003ccode\u003eV_cell_z14\u003c/code\u003e 0.2494 ml", "uniform: no zonal profile"], "zone:z15": ["\u003cb\u003ezone z15\u003c/b\u003e of 20, between periportal and pericentral", "vascular space \u003ccode\u003eV_vas_z15\u003c/code\u003e 0.0759 ml, cells \u003ccode\u003eV_cell_z15\u003c/code\u003e 0.2494 ml", "uniform: no zonal profile"], "zone:z16": ["\u003cb\u003ezone z16\u003c/b\u003e of 20, between periportal and pericentral", "vascular space \u003ccode\u003eV_vas_z16\u003c/code\u003e 0.0759 ml, cells \u003ccode\u003eV_cell_z16\u003c/code\u003e 0.2494 ml", "uniform: no zonal profile"], "zone:z17": ["\u003cb\u003ezone z17\u003c/b\u003e of 20, between periportal and pericentral", "vascular space \u003ccode\u003eV_vas_z17\u003c/code\u003e 0.0759 ml, cells \u003ccode\u003eV_cell_z17\u003c/code\u003e 0.2494 ml", "uniform: no zonal profile"], "zone:z18": ["\u003cb\u003ezone z18\u003c/b\u003e of 20, between periportal and pericentral", "vascular space \u003ccode\u003eV_vas_z18\u003c/code\u003e 0.0759 ml, cells \u003ccode\u003eV_cell_z18\u003c/code\u003e 0.2494 ml", "uniform: no zonal profile"], "zone:z19": ["\u003cb\u003ezone z19\u003c/b\u003e of 20, between periportal and pericentral", "vascular space \u003ccode\u003eV_vas_z19\u003c/code\u003e 0.0759 ml, cells \u003ccode\u003eV_cell_z19\u003c/code\u003e 0.2494 ml", "uniform: no zonal profile"], "zone:z2": ["\u003cb\u003ezone z2\u003c/b\u003e of 20, between periportal and pericentral", "vascular space \u003ccode\u003eV_vas_z2\u003c/code\u003e 0.0759 ml, cells \u003ccode\u003eV_cell_z2\u003c/code\u003e 0.2494 ml", "uniform: no zonal profile"], "zone:z20": ["\u003cb\u003ezone z20\u003c/b\u003e of 20, pericentral", "vascular space \u003ccode\u003eV_vas_z20\u003c/code\u003e 0.0759 ml, cells \u003ccode\u003eV_cell_z20\u003c/code\u003e 0.2494 ml", "uniform: no zonal profile"], "zone:z3": ["\u003cb\u003ezone z3\u003c/b\u003e of 20, between periportal and pericentral", "vascular space \u003ccode\u003eV_vas_z3\u003c/code\u003e 0.0759 ml, cells \u003ccode\u003eV_cell_z3\u003c/code\u003e 0.2494 ml", "uniform: no zonal profile"], "zone:z4": ["\u003cb\u003ezone z4\u003c/b\u003e of 20, between periportal and pericentral", "vascular space \u003ccode\u003eV_vas_z4\u003c/code\u003e 0.0759 ml, cells \u003ccode\u003eV_cell_z4\u003c/code\u003e 0.2494 ml", "uniform: no zonal profile"], "zone:z5": ["\u003cb\u003ezone z5\u003c/b\u003e of 20, between periportal and pericentral", "vascular space \u003ccode\u003eV_vas_z5\u003c/code\u003e 0.0759 ml, cells \u003ccode\u003eV_cell_z5\u003c/code\u003e 0.2494 ml", "uniform: no zonal profile"], "zone:z6": ["\u003cb\u003ezone z6\u003c/b\u003e of 20, between periportal and pericentral", "vascular space \u003ccode\u003eV_vas_z6\u003c/code\u003e 0.0759 ml, cells \u003ccode\u003eV_cell_z6\u003c/code\u003e 0.2494 ml", "uniform: no zonal profile"], "zone:z7": ["\u003cb\u003ezone z7\u003c/b\u003e of 20, between periportal and pericentral", "vascular space \u003ccode\u003eV_vas_z7\u003c/code\u003e 0.0759 ml, cells \u003ccode\u003eV_cell_z7\u003c/code\u003e 0.2494 ml", "uniform: no zonal profile"], "zone:z8": ["\u003cb\u003ezone z8\u003c/b\u003e of 20, between periportal and pericentral", "vascular space \u003ccode\u003eV_vas_z8\u003c/code\u003e 0.0759 ml, cells \u003ccode\u003eV_cell_z8\u003c/code\u003e 0.2494 ml", "uniform: no zonal profile"], "zone:z9": ["\u003cb\u003ezone z9\u003c/b\u003e of 20, between periportal and pericentral", "vascular space \u003ccode\u003eV_vas_z9\u003c/code\u003e 0.0759 ml, cells \u003ccode\u003eV_cell_z9\u003c/code\u003e 0.2494 ml", "uniform: no zonal profile"]};
const card = root.querySelector('.pkf-card');
const esc = s => s.replace(/[&<>]/g, c => ({'&':'&amp;','<':'&lt;','>':'&gt;'})[c]);
root.querySelectorAll('svg [data-k]').forEach(el => {
  el.addEventListener('mousemove', ev => {
    const k = el.dataset.k;
    const rows = k.startsWith('txt:') ? [esc(k.slice(4))] : CARDS[k];
    if (!rows) return;
    ev.stopPropagation();
    card.innerHTML = rows.map(r => `<div>${r}</div>`).join('');
    card.style.display = 'block';
    card.style.left = Math.min(ev.clientX + 14, window.innerWidth - card.offsetWidth - 8) + 'px';
    card.style.top = Math.min(ev.clientY + 14, window.innerHeight - card.offsetHeight - 8) + 'px';
  });
  el.addEventListener('mouseleave', () => card.style.display = 'none');
});
})();
</script>
</div>

<div id="pkf-machine_perfusion_liver-schematic" class="pkf-figure">
<style>#pkf-machine_perfusion_liver-schematic{display:block;max-width:1310px;margin:1.2em auto;padding:8px;background:#fff;color:#1f2a2e;border-radius:8px;font:14px/1.45 system-ui, sans-serif}#pkf-machine_perfusion_liver-schematic > svg{width:100%;height:auto;display:block}#pkf-machine_perfusion_liver-schematic [data-k]{cursor:help}#pkf-machine_perfusion_liver-schematic path[data-k]:hover{filter:brightness(1.12) drop-shadow(0 0 2px #0006)}#pkf-machine_perfusion_liver-schematic .pkf-legend{margin:4px 0 0;font-size:12.5px;color:#555}#pkf-machine_perfusion_liver-schematic .pkf-legend a{color:#00796b}#pkf-machine_perfusion_liver-schematic .pkf-card{position:fixed;pointer-events:none;max-width:380px;background:#fff;color:#1f2a2e;border:1px solid #d5dde0;border-radius:8px;box-shadow:0 6px 24px #0002;padding:8px 10px;font-size:12.5px;display:none;z-index:10}#pkf-machine_perfusion_liver-schematic .pkf-card div{margin:2px 0}#pkf-machine_perfusion_liver-schematic .pkf-card code{font-size:11.5px;color:#666}#pkf-machine_perfusion_liver-schematic .pkf-card .b{display:inline-block;font:700 10px monospace;color:#fff;background:#6d6d6d;border-radius:3px;padding:0 4px}</style>
<svg xmlns="http://www.w3.org/2000/svg" width="1310" height="594" viewBox="0 0 1310 594" role="img" aria-labelledby="pkf-machine_perfusion_liver-schematic-pkf-title">
<title id="pkf-machine_perfusion_liver-schematic-pkf-title">rat liver in a normothermic machine perfusion</title>
<style>#pkf-machine_perfusion_liver-schematic .pkf-t{font-family:'DejaVu Sans Mono', Menlo, Consolas, 'Liberation Mono', monospace;font-size:12px;fill:#1f2328}#pkf-machine_perfusion_liver-schematic .pkf-s{font-size:11px}#pkf-machine_perfusion_liver-schematic .pkf-h{font-size:16px;font-weight:700}#pkf-machine_perfusion_liver-schematic .pkf-b{font-weight:700}#pkf-machine_perfusion_liver-schematic .pkf-dim{fill:#57606a}#pkf-machine_perfusion_liver-schematic .pkf-org{fill:#f6f8fa;stroke:#8c959f;stroke-width:1.2}#pkf-machine_perfusion_liver-schematic .pkf-ven{fill:#dbe7fb;stroke:#4269d0;stroke-width:1.2}#pkf-machine_perfusion_liver-schematic .pkf-art{fill:#fbe0e0;stroke:#d0413e;stroke-width:1.2}#pkf-machine_perfusion_liver-schematic .pkf-por{fill:#efe3fa;stroke:#8a4fc0;stroke-width:1.2}#pkf-machine_perfusion_liver-schematic .pkf-lum{fill:#fff7e0;stroke:#b7891d;stroke-width:1.2}#pkf-machine_perfusion_liver-schematic .pkf-seg{fill:#ffffff;stroke:#b7891d;stroke-width:1}#pkf-machine_perfusion_liver-schematic .pkf-line{stroke:#57606a;stroke-width:1.4;fill:none}#pkf-machine_perfusion_liver-schematic .pkf-res{fill:#eef3f8;stroke:#57606a;stroke-width:1.2}</style>
<defs>
<marker id="pkf-machine_perfusion_liver-schematic-pkf-arrow" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path d="M0,0 L10,5 L0,10 z" fill="#57606a"/></marker>
</defs>
<rect x="0" y="0" width="1310" height="594" fill="#ffffff"/>
<g class="pkf-temp" data-k="temperature">
<circle cx="158.0" cy="30.0" r="11.0" fill="#fff" stroke="#8a8f93" stroke-width="1.3"/><rect x="156.4" y="23.5" width="3.2" height="11.0" rx="1.6" fill="#dbdbdb" stroke="#3a3a3a" stroke-width="0.9"/><circle cx="158.0" cy="35.5" r="2.9" fill="#a3a3a3" stroke="#3a3a3a" stroke-width="0.9"/>
<text class="pkf-t" x="179" y="34.2" data-size="12">temperature 37 °C, the rates scaled by f_T</text>
</g>
<g class="pkf-box" data-k="reservoir">
<rect class="pkf-res" x="16" y="16" width="83" height="552" rx="5"/>
<text class="pkf-t pkf-b" x="24" y="34.2" data-size="12">reservoir</text>
<text class="pkf-t pkf-dim" x="24" y="54.2" data-size="12">480 ml</text>
<g data-k="sub:glc">
<rect style="fill:#4269d0;fill-opacity:.28;stroke:#4269d0;stroke-width:1.2" x="24" y="68" width="30.5" height="16" rx="4"/>
<text class="pkf-t pkf-s" x="29" y="79.8" data-size="11">glc</text>
</g>
<g data-k="sub:o2">
<rect style="fill:#efb118;fill-opacity:.28;stroke:#efb118;stroke-width:1.2" x="24" y="88" width="23.6" height="16" rx="4"/>
<text class="pkf-t pkf-s" x="29" y="99.8" data-size="11">o2</text>
</g>
<g data-k="sub:lac">
<rect style="fill:#ff725c;fill-opacity:.28;stroke:#ff725c;stroke-width:1.2" x="24" y="108" width="30.5" height="16" rx="4"/>
<text class="pkf-t pkf-s" x="29" y="119.8" data-size="11">lac</text>
</g>
<g data-k="sub:co2">
<rect style="fill:#6cc5b0;fill-opacity:.28;stroke:#6cc5b0;stroke-width:1.2" x="24" y="128" width="30.5" height="16" rx="4"/>
<text class="pkf-t pkf-s" x="29" y="139.8" data-size="11">co2</text>
</g>
<g data-k="sub:hco3">
<rect style="fill:#3ca951;fill-opacity:.28;stroke:#3ca951;stroke-width:1.2" x="24" y="148" width="37.3" height="16" rx="4"/>
<text class="pkf-t pkf-s" x="29" y="159.8" data-size="11">hco3</text>
</g>
<g data-k="sub:h">
<rect style="fill:#ff8ab7;fill-opacity:.28;stroke:#ff8ab7;stroke-width:1.2" x="24" y="168" width="16.8" height="16" rx="4"/>
<text class="pkf-t pkf-s" x="29" y="179.8" data-size="11">h</text>
</g>
<g data-k="sub:k">
<rect style="fill:#a463f2;fill-opacity:.28;stroke:#a463f2;stroke-width:1.2" x="24" y="188" width="16.8" height="16" rx="4"/>
<text class="pkf-t pkf-s" x="29" y="199.8" data-size="11">k</text>
</g>
<g data-k="sub:alt">
<rect style="fill:#97bbf5;fill-opacity:.28;stroke:#97bbf5;stroke-width:1.2" x="24" y="208" width="30.5" height="16" rx="4"/>
<text class="pkf-t pkf-s" x="29" y="219.8" data-size="11">alt</text>
</g>
<g data-k="sub:ast">
<rect style="fill:#9c6b4e;fill-opacity:.28;stroke:#9c6b4e;stroke-width:1.2" x="24" y="228" width="30.5" height="16" rx="4"/>
<text class="pkf-t pkf-s" x="29" y="239.8" data-size="11">ast</text>
</g>
<g data-k="sub:ldh">
<rect style="fill:#9498a0;fill-opacity:.28;stroke:#9498a0;stroke-width:1.2" x="24" y="248" width="30.5" height="16" rx="4"/>
<text class="pkf-t pkf-s" x="29" y="259.9" data-size="11">ldh</text>
</g>
<g data-k="sub:damp">
<rect style="fill:#17becf;fill-opacity:.28;stroke:#17becf;stroke-width:1.2" x="24" y="268" width="37.3" height="16" rx="4"/>
<text class="pkf-t pkf-s" x="29" y="279.9" data-size="11">damp</text>
</g>
<g data-k="sub:hbo2">
<rect style="fill:#bcbd22;fill-opacity:.28;stroke:#bcbd22;stroke-width:1.2" x="24" y="288" width="37.3" height="16" rx="4"/>
<text class="pkf-t pkf-s" x="29" y="299.9" data-size="11">hbo2</text>
</g>
<g data-k="sub:tca">
<rect style="fill:#393b79;fill-opacity:.28;stroke:#393b79;stroke-width:1.2" x="24" y="308" width="30.5" height="16" rx="4"/>
<text class="pkf-t pkf-s" x="29" y="319.9" data-size="11">tca</text>
</g>
</g>
<g class="pkf-box" data-k="pump">
<rect class="pkf-org" x="139" y="70" width="729" height="50" rx="5"/>
<circle cx="158.0" cy="86.0" r="12.0" fill="#fff" stroke="#8a8f93" stroke-width="1.3"/><circle cx="158.0" cy="86.0" r="7.2" fill="#dbdbdb" stroke="#3a3a3a" stroke-width="1"/><path d="M154.7,81.0 L163.7,86.0 L154.7,91.0 Z" fill="#a3a3a3" stroke="#3a3a3a" stroke-width="0.8"/>
<text class="pkf-t pkf-b" x="179" y="89.2" data-size="12">pump</text>
<text class="pkf-t pkf-dim" x="179" y="109.2" data-size="12">3 ml/min</text>
<g class="pkf-proc" data-k="txt:FLO: Q_pump 3 ml/min, 0.415 ml/min/g of the organ">
<rect style="fill:#eef6ff;stroke:#0969da" x="303.1" y="77" width="30.5" height="16" rx="4"/>
<text class="pkf-t pkf-s pkf-b" x="308.1" y="88.8" data-size="11">FLO</text>
<text class="pkf-t" x="339.6" y="89.2" data-size="12">Q_pump 3 ml/min, 0.415 ml/min/g of the organ</text>
</g>
</g>
<line class="pkf-line" x1="99" y1="85" x2="139" y2="85" marker-end="url(#pkf-machine_perfusion_liver-schematic-pkf-arrow)"/>
<line class="pkf-line" x1="158" y1="120" x2="158" y2="144" marker-end="url(#pkf-machine_perfusion_liver-schematic-pkf-arrow)"/>
<g class="pkf-box" data-k="inflow">
<rect class="pkf-org" x="139" y="144" width="729" height="76" rx="5"/>
<circle cx="158.0" cy="160.0" r="12.0" fill="#fff" stroke="#8a8f93" stroke-width="1.3"/><rect x="151.2" y="155.4" width="13.4" height="9.1" rx="1.5" fill="#dbdbdb" stroke="#3a3a3a" stroke-width="1"/><path d="M153.2,157.7 h9.4" stroke="#3a3a3a" stroke-width="0.7"/><path d="M153.2,160.0 h9.4" stroke="#3a3a3a" stroke-width="0.7"/><path d="M153.2,162.3 h9.4" stroke="#3a3a3a" stroke-width="0.7"/>
<text class="pkf-t pkf-b" x="179" y="163.2" data-size="12">inflow tubing</text>
<text class="pkf-t pkf-dim" x="179" y="183.2" data-size="12">10 ml</text>
<text class="pkf-t pkf-dim" x="179" y="203.2" data-size="12">oxygenator</text>
<g class="pkf-proc" data-k="txt:OXY: O2 towards pO2 50 kPa, k_oxy 35.18 1/min">
<rect style="fill:#e7f7f9;stroke:#0e7c86" x="303.1" y="151" width="30.5" height="16" rx="4"/>
<text class="pkf-t pkf-s pkf-b" x="308.1" y="162.8" data-size="11">OXY</text>
<text class="pkf-t" x="339.6" y="163.2" data-size="12">O2 towards pO2 50 kPa, k_oxy 35.18 1/min</text>
</g>
<g class="pkf-proc" data-k="txt:OXY: CO2 towards pCO2 5.066 kPa of the sweep gas, k_oxy_co2 2 1/min">
<rect style="fill:#e7f7f9;stroke:#0e7c86" x="303.1" y="171" width="30.5" height="16" rx="4"/>
<text class="pkf-t pkf-s pkf-b" x="308.1" y="182.8" data-size="11">OXY</text>
<text class="pkf-t" x="339.6" y="183.2" data-size="12">CO2 towards pCO2 5.066 kPa of the sweep gas,</text>
<text class="pkf-t" x="339.6" y="203.2" data-size="12">k_oxy_co2 2 1/min</text>
</g>
<g class="pkf-sink" data-k="gas">
<rect style="fill:#eef6fb;stroke:#4a90a4;stroke-width:1.4" x="775" y="149" width="83" height="66" rx="6"/>
<text class="pkf-t pkf-b" x="783" y="165.2" data-size="12">sweep gas</text>
<g data-k="sub:o2">
<rect style="fill:#efb118;fill-opacity:.28;stroke:#efb118;stroke-width:1.2" x="783" y="173" width="23.6" height="16" rx="4"/>
<text class="pkf-t pkf-s" x="788" y="184.8" data-size="11">o2</text>
</g>
<g data-k="sub:co2">
<rect style="fill:#6cc5b0;fill-opacity:.28;stroke:#6cc5b0;stroke-width:1.2" x="783" y="193" width="30.5" height="16" rx="4"/>
<text class="pkf-t pkf-s" x="788" y="204.8" data-size="11">co2</text>
</g>
</g>
<line class="pkf-line" x1="773" y1="181" x2="753" y2="181" marker-end="url(#pkf-machine_perfusion_liver-schematic-pkf-arrow)"/>
<line class="pkf-line" x1="753" y1="201" x2="773" y2="201" marker-end="url(#pkf-machine_perfusion_liver-schematic-pkf-arrow)"/>
</g>
<line class="pkf-line" x1="158" y1="220" x2="158" y2="244" marker-end="url(#pkf-machine_perfusion_liver-schematic-pkf-arrow)"/>
<g class="pkf-box" data-k="li">
<rect class="pkf-org" x="139" y="244" width="729" height="250" rx="5"/>
<circle cx="158.0" cy="260.0" r="12.0" fill="#fff" stroke="#8a8f93" stroke-width="1.3"/><svg x="150.5" y="252.6" width="14.9" height="14.9" viewBox="40.79 55.71 26.08 16.34" preserveAspectRatio="xMidYMid meet"><path d="M54.19,57.24 50.98,56.80 49.12,56.68 46.54,56.70 45.40,56.84 44.88,56.99 44.30,57.32 43.45,58.08 42.80,58.87 42.34,59.64 42.09,60.23 41.83,61.24 41.76,61.98 41.91,65.68 42.13,68.27 42.44,70.04 42.65,70.65 42.90,71.01 43.10,71.09 43.74,71.05 45.03,70.64 46.83,69.76 50.67,67.59 52.37,66.86 54.66,65.71 55.61,65.35 57.00,64.53 58.22,64.09 60.77,63.35 61.95,62.88 65.18,61.05 65.74,60.50 65.91,60.05 65.87,59.49 65.81,59.33 65.55,59.06 64.59,58.61 63.27,58.25 59.16,57.45 57.27,57.31Z" fill="#6b6b6b" stroke="#3a3a3a" stroke-width="1.461" fill-rule="evenodd"/></svg>
<text class="pkf-t pkf-b" x="179" y="263.2" data-size="12">liver li</text>
<text class="pkf-t pkf-dim" x="179" y="283.2" data-size="12">7.229 g</text>
<text class="pkf-t pkf-dim" x="179" y="303.2" data-size="12">20 zones</text>
<text class="pkf-t pkf-dim" x="303.1" y="263.2" data-size="12">periportal z1</text>
<g class="pkf-zone" data-k="zone:z1">
<rect style="fill:rgb(246,246,246);stroke:#8c959f;stroke-width:1" x="407.8" y="251" width="12" height="16" rx="0"/>
</g>
<g class="pkf-zone" data-k="zone:z2">
<rect style="fill:rgb(244,244,244);stroke:#8c959f;stroke-width:1" x="419.8" y="251" width="12" height="16" rx="0"/>
</g>
<g class="pkf-zone" data-k="zone:z3">
<rect style="fill:rgb(242,242,242);stroke:#8c959f;stroke-width:1" x="431.8" y="251" width="12" height="16" rx="0"/>
</g>
<g class="pkf-zone" data-k="zone:z4">
<rect style="fill:rgb(240,240,240);stroke:#8c959f;stroke-width:1" x="443.8" y="251" width="12" height="16" rx="0"/>
</g>
<g class="pkf-zone" data-k="zone:z5">
<rect style="fill:rgb(238,238,238);stroke:#8c959f;stroke-width:1" x="455.8" y="251" width="12" height="16" rx="0"/>
</g>
<g class="pkf-zone" data-k="zone:z6">
<rect style="fill:rgb(235,235,235);stroke:#8c959f;stroke-width:1" x="467.8" y="251" width="12" height="16" rx="0"/>
</g>
<g class="pkf-zone" data-k="zone:z7">
<rect style="fill:rgb(233,233,233);stroke:#8c959f;stroke-width:1" x="479.8" y="251" width="12" height="16" rx="0"/>
</g>
<g class="pkf-zone" data-k="zone:z8">
<rect style="fill:rgb(231,231,231);stroke:#8c959f;stroke-width:1" x="491.8" y="251" width="12" height="16" rx="0"/>
</g>
<g class="pkf-zone" data-k="zone:z9">
<rect style="fill:rgb(229,229,229);stroke:#8c959f;stroke-width:1" x="503.8" y="251" width="12" height="16" rx="0"/>
</g>
<g class="pkf-zone" data-k="zone:z10">
<rect style="fill:rgb(227,227,227);stroke:#8c959f;stroke-width:1" x="515.8" y="251" width="12" height="16" rx="0"/>
</g>
<g class="pkf-zone" data-k="zone:z11">
<rect style="fill:rgb(225,225,225);stroke:#8c959f;stroke-width:1" x="527.8" y="251" width="12" height="16" rx="0"/>
</g>
<g class="pkf-zone" data-k="zone:z12">
<rect style="fill:rgb(223,223,223);stroke:#8c959f;stroke-width:1" x="539.8" y="251" width="12" height="16" rx="0"/>
</g>
<g class="pkf-zone" data-k="zone:z13">
<rect style="fill:rgb(221,221,221);stroke:#8c959f;stroke-width:1" x="551.8" y="251" width="12" height="16" rx="0"/>
</g>
<g class="pkf-zone" data-k="zone:z14">
<rect style="fill:rgb(219,219,219);stroke:#8c959f;stroke-width:1" x="563.8" y="251" width="12" height="16" rx="0"/>
</g>
<g class="pkf-zone" data-k="zone:z15">
<rect style="fill:rgb(217,217,217);stroke:#8c959f;stroke-width:1" x="575.8" y="251" width="12" height="16" rx="0"/>
</g>
<g class="pkf-zone" data-k="zone:z16">
<rect style="fill:rgb(214,214,214);stroke:#8c959f;stroke-width:1" x="587.8" y="251" width="12" height="16" rx="0"/>
</g>
<g class="pkf-zone" data-k="zone:z17">
<rect style="fill:rgb(212,212,212);stroke:#8c959f;stroke-width:1" x="599.8" y="251" width="12" height="16" rx="0"/>
</g>
<g class="pkf-zone" data-k="zone:z18">
<rect style="fill:rgb(210,210,210);stroke:#8c959f;stroke-width:1" x="611.8" y="251" width="12" height="16" rx="0"/>
</g>
<g class="pkf-zone" data-k="zone:z19">
<rect style="fill:rgb(208,208,208);stroke:#8c959f;stroke-width:1" x="623.8" y="251" width="12" height="16" rx="0"/>
</g>
<g class="pkf-zone" data-k="zone:z20">
<rect style="fill:rgb(206,206,206);stroke:#8c959f;stroke-width:1" x="635.8" y="251" width="12" height="16" rx="0"/>
</g>
<line class="pkf-line" x1="651.8" y1="259" x2="667.8" y2="259" marker-end="url(#pkf-machine_perfusion_liver-schematic-pkf-arrow)"/>
<text class="pkf-t pkf-dim" x="673.8" y="263.2" data-size="12">z20 pericentral</text>
<g data-k="sub:glc">
<rect style="fill:#4269d0;fill-opacity:.28;stroke:#4269d0;stroke-width:1.2" x="303.1" y="271" width="30.5" height="16" rx="4"/>
<text class="pkf-t pkf-s" x="308.1" y="282.9" data-size="11">glc</text>
</g>
<g data-k="sub:o2">
<rect style="fill:#efb118;fill-opacity:.28;stroke:#efb118;stroke-width:1.2" x="339.6" y="271" width="23.6" height="16" rx="4"/>
<text class="pkf-t pkf-s" x="344.6" y="282.9" data-size="11">o2</text>
</g>
<g data-k="sub:lac">
<rect style="fill:#ff725c;fill-opacity:.28;stroke:#ff725c;stroke-width:1.2" x="369.2" y="271" width="30.5" height="16" rx="4"/>
<text class="pkf-t pkf-s" x="374.2" y="282.9" data-size="11">lac</text>
</g>
<g data-k="sub:co2">
<rect style="fill:#ffffff;stroke:#6cc5b0;stroke-width:1.2;stroke-dasharray:3 2" x="405.7" y="271" width="30.5" height="16" rx="4"/>
<text class="pkf-t pkf-s" x="410.7" y="282.9" data-size="11">co2</text>
</g>
<g data-k="sub:hco3">
<rect style="fill:#ffffff;stroke:#3ca951;stroke-width:1.2;stroke-dasharray:3 2" x="442.1" y="271" width="37.3" height="16" rx="4"/>
<text class="pkf-t pkf-s" x="447.1" y="282.9" data-size="11">hco3</text>
</g>
<g data-k="sub:h">
<rect style="fill:#ffffff;stroke:#ff8ab7;stroke-width:1.2;stroke-dasharray:3 2" x="485.4" y="271" width="16.8" height="16" rx="4"/>
<text class="pkf-t pkf-s" x="490.4" y="282.9" data-size="11">h</text>
</g>
<g data-k="sub:k">
<rect style="fill:#a463f2;fill-opacity:.28;stroke:#a463f2;stroke-width:1.2" x="508.2" y="271" width="16.8" height="16" rx="4"/>
<text class="pkf-t pkf-s" x="513.2" y="282.9" data-size="11">k</text>
</g>
<g data-k="sub:alt">
<rect style="fill:#97bbf5;fill-opacity:.28;stroke:#97bbf5;stroke-width:1.2" x="531.1" y="271" width="30.5" height="16" rx="4"/>
<text class="pkf-t pkf-s" x="536.1" y="282.9" data-size="11">alt</text>
</g>
<g data-k="sub:ast">
<rect style="fill:#9c6b4e;fill-opacity:.28;stroke:#9c6b4e;stroke-width:1.2" x="567.5" y="271" width="30.5" height="16" rx="4"/>
<text class="pkf-t pkf-s" x="572.5" y="282.9" data-size="11">ast</text>
</g>
<g data-k="sub:ldh">
<rect style="fill:#9498a0;fill-opacity:.28;stroke:#9498a0;stroke-width:1.2" x="604" y="271" width="30.5" height="16" rx="4"/>
<text class="pkf-t pkf-s" x="609" y="282.9" data-size="11">ldh</text>
</g>
<g data-k="sub:damp">
<rect style="fill:#ffffff;stroke:#17becf;stroke-width:1.2;stroke-dasharray:3 2" x="640.4" y="271" width="37.3" height="16" rx="4"/>
<text class="pkf-t pkf-s" x="645.4" y="282.9" data-size="11">damp</text>
</g>
<g data-k="sub:hbo2">
<rect style="fill:#ffffff;stroke:#bcbd22;stroke-width:1.2;stroke-dasharray:3 2" x="683.7" y="271" width="37.3" height="16" rx="4"/>
<text class="pkf-t pkf-s" x="688.7" y="282.9" data-size="11">hbo2</text>
</g>
<g data-k="sub:tca">
<rect style="fill:#ffffff;stroke:#393b79;stroke-width:1.2;stroke-dasharray:3 2" x="303.1" y="291" width="30.5" height="16" rx="4"/>
<text class="pkf-t pkf-s" x="308.1" y="302.9" data-size="11">tca</text>
</g>
<g class="pkf-proc" data-k="txt:TRA: glucose import, oxygen import, lactate export with a proton">
<rect style="fill:#e6f6ec;stroke:#1a7f37" x="303.1" y="311" width="30.5" height="16" rx="4"/>
<text class="pkf-t pkf-s pkf-b" x="308.1" y="322.9" data-size="11">TRA</text>
<text class="pkf-t" x="339.6" y="323.2" data-size="12">glucose import, oxygen import, lactate export with</text>
<text class="pkf-t" x="339.6" y="343.2" data-size="12">a proton</text>
</g>
<g class="pkf-proc" data-k="txt:MET: glycogenolysis, glycolysis, lactate dehydrogenase, ATP use, TCA cycle, oxidative phosphorylation, pentose phosphate pathway">
<rect style="fill:#e8f0fe;stroke:#1a56db" x="303.1" y="351" width="30.5" height="16" rx="4"/>
<text class="pkf-t pkf-s pkf-b" x="308.1" y="362.9" data-size="11">MET</text>
<text class="pkf-t" x="339.6" y="363.2" data-size="12">glycogenolysis, glycolysis, lactate dehydrogenase,</text>
<text class="pkf-t" x="339.6" y="383.2" data-size="12">ATP use, TCA cycle, oxidative phosphorylation,</text>
<text class="pkf-t" x="339.6" y="403.2" data-size="12">pentose phosphate pathway</text>
</g>
<g class="pkf-proc" data-k="txt:ROS: ROS production, ROS detoxification, glutathione reductase">
<rect style="fill:#fff0f6;stroke:#bf3989" x="303.1" y="411" width="30.5" height="16" rx="4"/>
<text class="pkf-t pkf-s pkf-b" x="308.1" y="422.9" data-size="11">ROS</text>
<text class="pkf-t" x="339.6" y="423.2" data-size="12">ROS production, ROS detoxification, glutathione</text>
<text class="pkf-t" x="339.6" y="443.2" data-size="12">reductase</text>
</g>
<g class="pkf-proc" data-k="txt:NEC: necrosis releases ALT, AST, LDH and potassium">
<rect style="fill:#fbe9e9;stroke:#a40e26" x="303.1" y="451" width="30.5" height="16" rx="4"/>
<text class="pkf-t pkf-s pkf-b" x="308.1" y="462.9" data-size="11">NEC</text>
<text class="pkf-t" x="339.6" y="463.2" data-size="12">necrosis releases ALT, AST, LDH and potassium</text>
</g>
<g class="pkf-proc" data-k="txt:BIL: bile secretion of the hepatocytes of every zone">
<rect style="fill:#fff1e5;stroke:#953800" x="303.1" y="471" width="30.5" height="16" rx="4"/>
<text class="pkf-t pkf-s pkf-b" x="308.1" y="482.9" data-size="11">BIL</text>
<text class="pkf-t" x="339.6" y="483.2" data-size="12">bile secretion of the hepatocytes of every zone</text>
</g>
<g class="pkf-sink" data-k="bile">
<rect style="fill:#e8f3eb;stroke:#3f8f55;stroke-width:1.4" x="812.2" y="249" width="45.8" height="26" rx="6"/>
<text class="pkf-t pkf-b" x="820.2" y="265.2" data-size="12">bile</text>
</g>
<line class="pkf-line" x1="790.2" y1="261" x2="810.2" y2="261" marker-end="url(#pkf-machine_perfusion_liver-schematic-pkf-arrow)"/>
</g>
<line class="pkf-line" x1="158" y1="494" x2="158" y2="518" marker-end="url(#pkf-machine_perfusion_liver-schematic-pkf-arrow)"/>
<g class="pkf-box" data-k="outflow">
<rect class="pkf-org" x="139" y="518" width="729" height="50" rx="5"/>
<circle cx="158.0" cy="534.0" r="12.0" fill="#fff" stroke="#8a8f93" stroke-width="1.3"/><path d="M150.8,537.6 C156.5,537.6 156.5,530.4 158.7,530.4 L165.2,530.4" fill="none" stroke="#3a3a3a" stroke-width="4" stroke-linecap="round"/><path d="M150.8,537.6 C156.5,537.6 156.5,530.4 158.7,530.4 L165.2,530.4" fill="none" stroke="#dbdbdb" stroke-width="2.2" stroke-linecap="round"/>
<text class="pkf-t pkf-b" x="179" y="537.2" data-size="12">outflow tubing</text>
<text class="pkf-t pkf-dim" x="179" y="557.2" data-size="12">10 ml</text>
</g>
<line class="pkf-line" x1="139" y1="533" x2="99" y2="533" marker-end="url(#pkf-machine_perfusion_liver-schematic-pkf-arrow)"/>
<text class="pkf-t pkf-h" x="896" y="32" data-size="16">rat liver in a normothermic machine</text>
<text class="pkf-t pkf-h" x="896" y="52" data-size="16">perfusion</text>
<text class="pkf-t pkf-dim" x="896" y="76.2" data-size="12">machine perfusion model machine_perfusion_liver</text>
<text class="pkf-t pkf-dim" x="896" y="96.2" data-size="12">rat liver li, 20 zones, 37 °C</text>
<text class="pkf-t pkf-b" x="896" y="122.2" data-size="12">perfusate</text>
<circle cx="901" cy="138" r="5" style="fill:#4269d0"/>
<text class="pkf-t pkf-b" x="912" y="142.2" data-size="12">glc</text>
<text class="pkf-t" x="953.8" y="142.2" data-size="12">glucose, fresh 6.5 mM</text>
<circle cx="901" cy="158" r="5" style="fill:#efb118"/>
<text class="pkf-t pkf-b" x="912" y="162.2" data-size="12">o2</text>
<text class="pkf-t" x="953.8" y="162.2" data-size="12">oxygen, fresh at pO2 50 kPa</text>
<circle cx="901" cy="178" r="5" style="fill:#ff725c"/>
<text class="pkf-t pkf-b" x="912" y="182.2" data-size="12">lac</text>
<text class="pkf-t" x="953.8" y="182.2" data-size="12">lactate, fresh 1 mM</text>
<circle cx="901" cy="198" r="5" style="fill:#6cc5b0"/>
<text class="pkf-t pkf-b" x="912" y="202.2" data-size="12">co2</text>
<text class="pkf-t" x="953.8" y="202.2" data-size="12">CO2, fresh at the buffer equilibrium, pCO2</text>
<text class="pkf-t" x="953.8" y="222.2" data-size="12">4.647 kPa</text>
<circle cx="901" cy="238" r="5" style="fill:#3ca951"/>
<text class="pkf-t pkf-b" x="912" y="242.2" data-size="12">hco3</text>
<text class="pkf-t" x="953.8" y="242.2" data-size="12">bicarbonate, fresh 17.76 mM</text>
<circle cx="901" cy="258" r="5" style="fill:#ff8ab7"/>
<text class="pkf-t pkf-b" x="912" y="262.2" data-size="12">h</text>
<text class="pkf-t" x="953.8" y="262.2" data-size="12">protons, fresh at pH 7.32</text>
<circle cx="901" cy="278" r="5" style="fill:#a463f2"/>
<text class="pkf-t pkf-b" x="912" y="282.2" data-size="12">k</text>
<text class="pkf-t" x="953.8" y="282.2" data-size="12">potassium, fresh 6.11 mM, released by</text>
<text class="pkf-t" x="953.8" y="302.2" data-size="12">necrosis</text>
<circle cx="901" cy="318" r="5" style="fill:#97bbf5"/>
<text class="pkf-t pkf-b" x="912" y="322.2" data-size="12">alt</text>
<text class="pkf-t" x="953.8" y="322.2" data-size="12">ALT, none fresh, released by necrosis</text>
<circle cx="901" cy="338" r="5" style="fill:#9c6b4e"/>
<text class="pkf-t pkf-b" x="912" y="342.2" data-size="12">ast</text>
<text class="pkf-t" x="953.8" y="342.2" data-size="12">AST, none fresh, released by necrosis</text>
<circle cx="901" cy="358" r="5" style="fill:#9498a0"/>
<text class="pkf-t pkf-b" x="912" y="362.2" data-size="12">ldh</text>
<text class="pkf-t" x="953.8" y="362.2" data-size="12">LDH, none fresh, released by necrosis</text>
<circle cx="901" cy="378" r="5" style="fill:#17becf"/>
<text class="pkf-t pkf-b" x="912" y="382.2" data-size="12">damp</text>
<text class="pkf-t" x="953.8" y="382.2" data-size="12">tracer damp, inert, none fresh</text>
<circle cx="901" cy="398" r="5" style="fill:#bcbd22"/>
<text class="pkf-t pkf-b" x="912" y="402.2" data-size="12">hbo2</text>
<text class="pkf-t" x="953.8" y="402.2" data-size="12">tracer hbo2, inert, none fresh</text>
<circle cx="901" cy="418" r="5" style="fill:#393b79"/>
<text class="pkf-t pkf-b" x="912" y="422.2" data-size="12">tca</text>
<text class="pkf-t" x="953.8" y="422.2" data-size="12">tracer tca, inert, none fresh</text>
<text class="pkf-t" x="896" y="446.2" data-size="12">The bicarbonate buffer acts at every site; every</text>
<text class="pkf-t" x="896" y="466.2" data-size="12">quantity is observable at every site of the circuit</text>
<text class="pkf-t" x="896" y="486.2" data-size="12">and in every zone.</text>
<text class="pkf-t pkf-b" x="896" y="512.2" data-size="12">key</text>
<rect style="fill:#57606a;fill-opacity:.28;stroke:#57606a;stroke-width:1.2" x="925.8" y="500" width="16.8" height="16" rx="4"/>
<text class="pkf-t pkf-s" x="930.8" y="511.9" data-size="11">q</text>
<text class="pkf-t" x="948.6" y="512.2" data-size="12">in the perfusate and the cells</text>
<rect style="fill:#ffffff;stroke:#57606a;stroke-width:1.2;stroke-dasharray:3 2" x="925.8" y="520" width="16.8" height="16" rx="4"/>
<text class="pkf-t pkf-s" x="930.8" y="531.9" data-size="11">q</text>
<text class="pkf-t" x="948.6" y="532.2" data-size="12">in the perfusate only</text>
<rect style="fill:#eef6ff;stroke:#0969da" x="1122.8" y="520" width="30.5" height="16" rx="4"/>
<text class="pkf-t pkf-s pkf-b" x="1127.8" y="531.9" data-size="11">FLO</text>
<text class="pkf-t" x="1159.3" y="532.2" data-size="12">pump flow</text>
<rect style="fill:#e7f7f9;stroke:#0e7c86" x="925.8" y="540" width="30.5" height="16" rx="4"/>
<text class="pkf-t pkf-s pkf-b" x="930.8" y="551.9" data-size="11">OXY</text>
<text class="pkf-t" x="962.2" y="552.2" data-size="12">oxygenator</text>
<rect style="fill:#e6f6ec;stroke:#1a7f37" x="1054.6" y="540" width="30.5" height="16" rx="4"/>
<text class="pkf-t pkf-s pkf-b" x="1059.6" y="551.9" data-size="11">TRA</text>
<text class="pkf-t" x="1091.1" y="552.2" data-size="12">transport</text>
<rect style="fill:#e8f0fe;stroke:#1a56db" x="1176" y="540" width="30.5" height="16" rx="4"/>
<text class="pkf-t pkf-s pkf-b" x="1181" y="551.9" data-size="11">MET</text>
<text class="pkf-t" x="1212.5" y="552.2" data-size="12">metabolism</text>
<rect style="fill:#fff0f6;stroke:#bf3989" x="925.8" y="560" width="30.5" height="16" rx="4"/>
<text class="pkf-t pkf-s pkf-b" x="930.8" y="571.9" data-size="11">ROS</text>
<text class="pkf-t" x="962.2" y="572.2" data-size="12">redox</text>
<rect style="fill:#fbe9e9;stroke:#a40e26" x="1017.4" y="560" width="30.5" height="16" rx="4"/>
<text class="pkf-t pkf-s pkf-b" x="1022.4" y="571.9" data-size="11">NEC</text>
<text class="pkf-t" x="1053.9" y="572.2" data-size="12">necrosis and release</text>
<rect style="fill:#fff1e5;stroke:#953800" x="1220.7" y="560" width="30.5" height="16" rx="4"/>
<text class="pkf-t pkf-s pkf-b" x="1225.7" y="571.9" data-size="11">BIL</text>
<text class="pkf-t" x="1257.1" y="572.2" data-size="12">bile</text>
</svg>
<p class="pkf-legend">Hover the circuit, the organ, its zones, the chips and the process lines for details.<br>Created with <a href="https://github.com/matthiaskoenig/pkpdsim">pkpdsim</a> 0.61.0 (<a href="https://matthiaskoenig.github.io/pkpdsim/perfusion/">machine perfusion library</a>) from the model definition; organ icons after the anatomograms of the <a href="https://www.ebi.ac.uk/gxa">Expression Atlas</a> and the <a href="https://www.proteinatlas.org">Human Protein Atlas</a> (<a href="https://github.com/ebi-gene-expression-group/anatomogram">anatomogram</a>, <a href="https://creativecommons.org/licenses/by/4.0/">CC BY 4.0</a>).</p><div class="pkf-card" role="tooltip"></div>
<script>
(() => {
const root = document.getElementById('pkf-machine_perfusion_liver-schematic');
const CARDS = {"bile": ["\u003cb\u003ebile\u003c/b\u003e", "secreted by the hepatocytes of every zone", "observers \u003ccode\u003ebile\u003c/code\u003e (\u00b5l) and \u003ccode\u003ebile_rate\u003c/code\u003e (\u00b5l/min)"], "gas": ["\u003cb\u003esweep gas\u003c/b\u003e of the oxygenator", "O2 into the perfusate, towards 50 kPa", "CO2 out of the perfusate, towards 5.066 kPa"], "inflow": ["\u003cb\u003einflow tubing with the oxygenator\u003c/b\u003e \u003ccode\u003eV_in\u003c/code\u003e", "volume 10 ml, residence time 3.333 min", "O2 towards pO2 50 kPa (\u003ccode\u003epO2_target\u003c/code\u003e), \u003ccode\u003ek_oxy\u003c/code\u003e 35.18 1/min", "CO2 towards pCO2 5.066 kPa of the sweep gas (\u003ccode\u003epCO2_gas\u003c/code\u003e), \u003ccode\u003ek_oxy_co2\u003c/code\u003e 2 1/min"], "li": ["\u003cb\u003eliver li\u003c/b\u003e \u003ccode\u003eM_li\u003c/code\u003e", "mass 7.229 g, density 1 kg/l, volume 7.229 ml", "vascular space 21 % (1.518 ml), cells 69 % (4.988 ml)", "20 zones in series from periportal to pericentral, each 1/20 of the volumes", "the core in the cells of every zone: glucose import, oxygen import, lactate export with a proton, glycogenolysis, glycolysis, lactate dehydrogenase, ATP use, TCA cycle, oxidative phosphorylation, pentose phosphate pathway, ROS production, ROS detoxification, glutathione reductase", "released by necrosis: ALT, AST, LDH, potassium", "secretes bile"], "outflow": ["\u003cb\u003eoutflow tubing\u003c/b\u003e \u003ccode\u003eV_out\u003c/code\u003e", "volume 10 ml"], "pump": ["\u003cb\u003epump\u003c/b\u003e \u003ccode\u003eQ_pump\u003c/code\u003e", "flow 3 ml/min, 0.415 ml/min/g of the organ", "the total flow of the circuit; an experiment sets the flow of its group"], "reservoir": ["\u003cb\u003ereservoir\u003c/b\u003e \u003ccode\u003eV_res\u003c/code\u003e", "volume 480 ml", "the perfusate: glc, o2, lac, co2, hco3, h, k, alt, ast, ldh, damp, hbo2, tca", "a medium change of an experiment replaces a fraction of it with fresh perfusate"], "sub:alt": ["\u003cb\u003ealt\u003c/b\u003e ALT", "none fresh, released by necrosis", "at every site \u003ccode\u003ealt_\u0026lt;site\u0026gt;\u003c/code\u003e"], "sub:ast": ["\u003cb\u003east\u003c/b\u003e AST", "none fresh, released by necrosis", "at every site \u003ccode\u003east_\u0026lt;site\u0026gt;\u003c/code\u003e"], "sub:co2": ["\u003cb\u003eco2\u003c/b\u003e CO2", "fresh at the buffer equilibrium, pCO2 4.647 kPa", "at every site \u003ccode\u003eco2_\u0026lt;site\u0026gt;\u003c/code\u003e"], "sub:damp": ["\u003cb\u003edamp\u003c/b\u003e tracer damp", "inert, none fresh", "at every site \u003ccode\u003edamp_\u0026lt;site\u0026gt;\u003c/code\u003e"], "sub:glc": ["\u003cb\u003eglc\u003c/b\u003e glucose", "fresh 6.5 mM", "at every site \u003ccode\u003eglc_\u0026lt;site\u0026gt;\u003c/code\u003e"], "sub:h": ["\u003cb\u003eh\u003c/b\u003e protons", "fresh at pH 7.32", "at every site \u003ccode\u003eh_\u0026lt;site\u0026gt;\u003c/code\u003e"], "sub:hbo2": ["\u003cb\u003ehbo2\u003c/b\u003e tracer hbo2", "inert, none fresh", "at every site \u003ccode\u003ehbo2_\u0026lt;site\u0026gt;\u003c/code\u003e"], "sub:hco3": ["\u003cb\u003ehco3\u003c/b\u003e bicarbonate", "fresh 17.76 mM", "at every site \u003ccode\u003ehco3_\u0026lt;site\u0026gt;\u003c/code\u003e"], "sub:k": ["\u003cb\u003ek\u003c/b\u003e potassium", "fresh 6.11 mM, released by necrosis", "at every site \u003ccode\u003ek_\u0026lt;site\u0026gt;\u003c/code\u003e"], "sub:lac": ["\u003cb\u003elac\u003c/b\u003e lactate", "fresh 1 mM", "at every site \u003ccode\u003elac_\u0026lt;site\u0026gt;\u003c/code\u003e"], "sub:ldh": ["\u003cb\u003eldh\u003c/b\u003e LDH", "none fresh, released by necrosis", "at every site \u003ccode\u003eldh_\u0026lt;site\u0026gt;\u003c/code\u003e"], "sub:o2": ["\u003cb\u003eo2\u003c/b\u003e oxygen", "fresh at pO2 50 kPa", "at every site \u003ccode\u003eo2_\u0026lt;site\u0026gt;\u003c/code\u003e"], "sub:tca": ["\u003cb\u003etca\u003c/b\u003e tracer tca", "inert, none fresh", "at every site \u003ccode\u003etca_\u0026lt;site\u0026gt;\u003c/code\u003e"], "temperature": ["\u003cb\u003etemperature\u003c/b\u003e \u003ccode\u003eT\u003c/code\u003e 37 \u00b0C", "the rates of the core scale with the Arrhenius factor \u003ccode\u003ef_T\u003c/code\u003e, 1 at 37 \u00b0C", "the solubility of oxygen rises in the cold"], "zone:z1": ["\u003cb\u003ezone z1\u003c/b\u003e of 20, periportal", "vascular space \u003ccode\u003eV_vas_z1\u003c/code\u003e 0.0759 ml, cells \u003ccode\u003eV_cell_z1\u003c/code\u003e 0.2494 ml", "uniform: no zonal profile"], "zone:z10": ["\u003cb\u003ezone z10\u003c/b\u003e of 20, between periportal and pericentral", "vascular space \u003ccode\u003eV_vas_z10\u003c/code\u003e 0.0759 ml, cells \u003ccode\u003eV_cell_z10\u003c/code\u003e 0.2494 ml", "uniform: no zonal profile"], "zone:z11": ["\u003cb\u003ezone z11\u003c/b\u003e of 20, between periportal and pericentral", "vascular space \u003ccode\u003eV_vas_z11\u003c/code\u003e 0.0759 ml, cells \u003ccode\u003eV_cell_z11\u003c/code\u003e 0.2494 ml", "uniform: no zonal profile"], "zone:z12": ["\u003cb\u003ezone z12\u003c/b\u003e of 20, between periportal and pericentral", "vascular space \u003ccode\u003eV_vas_z12\u003c/code\u003e 0.0759 ml, cells \u003ccode\u003eV_cell_z12\u003c/code\u003e 0.2494 ml", "uniform: no zonal profile"], "zone:z13": ["\u003cb\u003ezone z13\u003c/b\u003e of 20, between periportal and pericentral", "vascular space \u003ccode\u003eV_vas_z13\u003c/code\u003e 0.0759 ml, cells \u003ccode\u003eV_cell_z13\u003c/code\u003e 0.2494 ml", "uniform: no zonal profile"], "zone:z14": ["\u003cb\u003ezone z14\u003c/b\u003e of 20, between periportal and pericentral", "vascular space \u003ccode\u003eV_vas_z14\u003c/code\u003e 0.0759 ml, cells \u003ccode\u003eV_cell_z14\u003c/code\u003e 0.2494 ml", "uniform: no zonal profile"], "zone:z15": ["\u003cb\u003ezone z15\u003c/b\u003e of 20, between periportal and pericentral", "vascular space \u003ccode\u003eV_vas_z15\u003c/code\u003e 0.0759 ml, cells \u003ccode\u003eV_cell_z15\u003c/code\u003e 0.2494 ml", "uniform: no zonal profile"], "zone:z16": ["\u003cb\u003ezone z16\u003c/b\u003e of 20, between periportal and pericentral", "vascular space \u003ccode\u003eV_vas_z16\u003c/code\u003e 0.0759 ml, cells \u003ccode\u003eV_cell_z16\u003c/code\u003e 0.2494 ml", "uniform: no zonal profile"], "zone:z17": ["\u003cb\u003ezone z17\u003c/b\u003e of 20, between periportal and pericentral", "vascular space \u003ccode\u003eV_vas_z17\u003c/code\u003e 0.0759 ml, cells \u003ccode\u003eV_cell_z17\u003c/code\u003e 0.2494 ml", "uniform: no zonal profile"], "zone:z18": ["\u003cb\u003ezone z18\u003c/b\u003e of 20, between periportal and pericentral", "vascular space \u003ccode\u003eV_vas_z18\u003c/code\u003e 0.0759 ml, cells \u003ccode\u003eV_cell_z18\u003c/code\u003e 0.2494 ml", "uniform: no zonal profile"], "zone:z19": ["\u003cb\u003ezone z19\u003c/b\u003e of 20, between periportal and pericentral", "vascular space \u003ccode\u003eV_vas_z19\u003c/code\u003e 0.0759 ml, cells \u003ccode\u003eV_cell_z19\u003c/code\u003e 0.2494 ml", "uniform: no zonal profile"], "zone:z2": ["\u003cb\u003ezone z2\u003c/b\u003e of 20, between periportal and pericentral", "vascular space \u003ccode\u003eV_vas_z2\u003c/code\u003e 0.0759 ml, cells \u003ccode\u003eV_cell_z2\u003c/code\u003e 0.2494 ml", "uniform: no zonal profile"], "zone:z20": ["\u003cb\u003ezone z20\u003c/b\u003e of 20, pericentral", "vascular space \u003ccode\u003eV_vas_z20\u003c/code\u003e 0.0759 ml, cells \u003ccode\u003eV_cell_z20\u003c/code\u003e 0.2494 ml", "uniform: no zonal profile"], "zone:z3": ["\u003cb\u003ezone z3\u003c/b\u003e of 20, between periportal and pericentral", "vascular space \u003ccode\u003eV_vas_z3\u003c/code\u003e 0.0759 ml, cells \u003ccode\u003eV_cell_z3\u003c/code\u003e 0.2494 ml", "uniform: no zonal profile"], "zone:z4": ["\u003cb\u003ezone z4\u003c/b\u003e of 20, between periportal and pericentral", "vascular space \u003ccode\u003eV_vas_z4\u003c/code\u003e 0.0759 ml, cells \u003ccode\u003eV_cell_z4\u003c/code\u003e 0.2494 ml", "uniform: no zonal profile"], "zone:z5": ["\u003cb\u003ezone z5\u003c/b\u003e of 20, between periportal and pericentral", "vascular space \u003ccode\u003eV_vas_z5\u003c/code\u003e 0.0759 ml, cells \u003ccode\u003eV_cell_z5\u003c/code\u003e 0.2494 ml", "uniform: no zonal profile"], "zone:z6": ["\u003cb\u003ezone z6\u003c/b\u003e of 20, between periportal and pericentral", "vascular space \u003ccode\u003eV_vas_z6\u003c/code\u003e 0.0759 ml, cells \u003ccode\u003eV_cell_z6\u003c/code\u003e 0.2494 ml", "uniform: no zonal profile"], "zone:z7": ["\u003cb\u003ezone z7\u003c/b\u003e of 20, between periportal and pericentral", "vascular space \u003ccode\u003eV_vas_z7\u003c/code\u003e 0.0759 ml, cells \u003ccode\u003eV_cell_z7\u003c/code\u003e 0.2494 ml", "uniform: no zonal profile"], "zone:z8": ["\u003cb\u003ezone z8\u003c/b\u003e of 20, between periportal and pericentral", "vascular space \u003ccode\u003eV_vas_z8\u003c/code\u003e 0.0759 ml, cells \u003ccode\u003eV_cell_z8\u003c/code\u003e 0.2494 ml", "uniform: no zonal profile"], "zone:z9": ["\u003cb\u003ezone z9\u003c/b\u003e of 20, between periportal and pericentral", "vascular space \u003ccode\u003eV_vas_z9\u003c/code\u003e 0.0759 ml, cells \u003ccode\u003eV_cell_z9\u003c/code\u003e 0.2494 ml", "uniform: no zonal profile"]};
const card = root.querySelector('.pkf-card');
const esc = s => s.replace(/[&<>]/g, c => ({'&':'&amp;','<':'&lt;','>':'&gt;'})[c]);
root.querySelectorAll('svg [data-k]').forEach(el => {
  el.addEventListener('mousemove', ev => {
    const k = el.dataset.k;
    const rows = k.startsWith('txt:') ? [esc(k.slice(4))] : CARDS[k];
    if (!rows) return;
    ev.stopPropagation();
    card.innerHTML = rows.map(r => `<div>${r}</div>`).join('');
    card.style.display = 'block';
    card.style.left = Math.min(ev.clientX + 14, window.innerWidth - card.offsetWidth - 8) + 'px';
    card.style.top = Math.min(ev.clientY + 14, window.innerHeight - card.offsetHeight - 8) + 'px';
  });
  el.addEventListener('mouseleave', () => card.style.display = 'none');
});
})();
</script>
</div>

![machine_perfusion_liver_overview](images/machine_perfusion_liver_overview.svg)

![machine_perfusion_liver_setup](images/machine_perfusion_liver_setup.svg)

## How to cite

> König, M. (2026). *Rat liver in normothermic machine perfusion: a zonated model of function and injury*. Zenodo. https://doi.org/10.5281/zenodo.24763323

## License

* Source Code: [MIT](https://opensource.org/license/MIT)
* Documentation: [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/)
* Models: [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/)
* Data: [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/)

This program is distributed in the hope that it will be useful, but WITHOUT ANY
WARRANTY; without even the implied warranty of MERCHANTABILITY or FITNESS FOR A
PARTICULAR PURPOSE.

## Funding

Matthias König was supported by the Federal Ministry of Research, Technology and Space (BMFTR, Germany) within ATLAS by grant number 031L0304B and by the German Research Foundation (DFG) within the Research Unit Program FOR 5151 QuaLiPerF (Quantifying Liver Perfusion-Function Relationship in Complex Resection - A Systems Medicine Approach) by grant number 436883643 and by grant number 465194077 (Priority Programme SPP 2311, Subproject SimLivA). This work was supported by the BMBF-funded de.NBI Cloud within the German Network for Bioinformatics Infrastructure (de.NBI) (031A537B, 031A533A, 031A538A, 031A533B, 031A535A, 031A537C, 031A534A, 031A532B).

&copy; 2026 Matthias König
