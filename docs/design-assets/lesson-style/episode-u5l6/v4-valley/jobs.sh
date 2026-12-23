while [ $(date +%s) -lt $(date -d '2026-12-23 12:18:00' +%s) ]; do sleep 10; done
cat > w/list <<'L'
A|bg|A valley of layered hills at night with a small city of domes, minarets, houses and palms with warm golden windows in the middle distance at the bottom, clear emerald night sky with fine stars and a few thin soft clouds, a soft golden glow behind the far hills and a winding river of golden light that comes from it down to the dark stones in the foreground, as in valley.png.|
D|bg|Under water: a sea floor of layered dark rounded stones, corals, sea plants, fans and shells growing between the stones, edges touched by gold, a few soft shafts of golden light from the surface at the top, a few tiny fish far away near the borders.|
C|bg|A quiet night lake: horizontal water surface at two thirds of the height with small golden reflections, a domed pavilion with warm light and trees on the far shore of layered hills, dark stones, reeds and grasses at the near borders.|
E|bg|A quiet prayer hall at night: layers of pointed arches one behind the other, golden rim light on their edges, small hanging lanterns at the left and right sides only, warm light coming from a far mihrab low in the middle, simple dark carpet floor.|quran.jpg
B|bg|A night garden between layered hills: rose bushes, a small stone fountain with golden water, a pointed arch with a lantern, trees with white flowers, all in the lower third.|
shell|obj|A large open scallop shell with a glowing golden pearl, seen from the front: emerald ribs outside, warm cream inside in soft shadow, golden rim light.|
reciter|obj|The same faceless man of person.jpg (cream cap, dark beard, plain skin without any facial features, sage green robe) sitting on the floor in profile facing LEFT, reading an open glowing book on a carved wooden stand, blank pages; his front is lit by the golden light of the book, his back in deep green shadow.|person.jpg
boat|obj|A small dark wooden rowing boat seen exactly from the side, hull like a shallow bowl, one lit golden lantern in the middle on a short pole, golden rim light on the edge, no oars.|
butterfly|obj|A butterfly seen from above, wings open and symmetrical, golden geometric Islamic star pattern on deep emerald wings, thin golden rim, soft inner glow.|
chrys|obj|A chrysalis hanging from a small branch with two leaves, emerald and gold, glowing softly from inside, golden rim light.|
L
tr '\n' '\0' < w/list | xargs -0 -P4 -I{} bash -c 'IFS="|" read -r a b c d <<< "$1"; ./img.sh "$a" "$b" "$c" "$d"' _ {}
date; ls -la img
