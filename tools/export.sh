#!/usr/bin/env bash
# Run in an environment with KiCad 9.x. This exports the current project as edited.
set -eu
cd "$(dirname "$0")/../hardware"
mkdir -p ../output/fab
out=../output
kicad-cli version > "$out/kicad-version.txt"
kicad-cli sch erc --exit-code-violations -o "$out/ERC.txt" BE400.kicad_sch
kicad-cli pcb drc --schematic-parity --exit-code-violations -o "$out/DRC.txt" BE400.kicad_pcb
kicad-cli sch export pdf -o "$out/schematic.pdf" BE400.kicad_sch
kicad-cli sch export netlist --format kicadxml -o "$out/BE400.xml" BE400.kicad_sch
kicad-cli pcb export gerbers -l F.Cu,B.Cu,F.Mask,B.Mask,F.Silkscreen,Edge.Cuts -o "$out/fab/" BE400.kicad_pcb
kicad-cli pcb export drill --format excellon --excellon-units mm --excellon-separate-th -o "$out/fab/" BE400.kicad_pcb
kicad-cli pcb export svg --mode-single --exclude-drawing-sheet --fit-page-to-board --black-and-white -l F.Silkscreen,F.Mask,Edge.Cuts -o "$out/front.svg" BE400.kicad_pcb
python3 ../tools/verify.py
