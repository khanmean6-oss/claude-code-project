# claude-code-project

ប្លង់ផ្ទះល្វែងទំនើប លើដី 5 × 20 ម៉ែត្រ៖ ជាន់ផ្ទាល់ដី ជាន់ទី 1 និងសួនលើទេរ៉ាស់។

Design of a modern Khmer row house on a 5 × 20 m plot, shown as one web page with realistic views you can rotate, look around in and zoom, plus dimensioned plans, a section, elevations and window drawings. The page text is in Khmer.

## Open the page

```sh
cd row-house && python3 -m http.server 8000
```

Then open http://localhost:8000. The look-around rooms load three.js from jsDelivr and the font comes from the web, so those need internet.

## Folders

| Path | What it holds |
| --- | --- |
| `row-house/index.html` | The page. Dimensions, plans and drawings all come from the data at the top of its script. |
| `row-house/img/` | Rendered pictures: `s00`–`s35` outside, `cg`/`cf`/`ct` ground floor, first floor and terrace (`36` is from above), `pl`/`pk`/`pa`/`pb` room panoramas, and stills. |
| `row-house/img/hd/` | The same pictures at full size. The page loads one when the view rests, or when you zoom or open it full screen. |
| `render/` | Blender scripts that make the pictures. |
| `tests/zoom.js` | Playwright check of rotating, zooming and full-screen viewing, at desktop and phone width. |
| `tests/sharp.js` | Playwright check that the full-size pictures load. |

## Render again

Needs Python with `bpy` (made with 5.3.1) and `Pillow`, and the bark, leaf and ground textures from the npm package `@dgreenheck/ez-tree` 1.1.0:

```sh
cd render && mkdir -p ez out
npm pack @dgreenheck/ez-tree@1.1.0 && tar xzf dgreenheck-ez-tree-1.1.0.tgz -C ez
python sc.py front 1280 1280 90 out/front.png          # view, width, height, samples, output
python sc4.py cg 800 800 20 "out/cg%02d.png" 0,1,2     # turntable frames
python sc4.py pl 2560 1280 40 out/pl.png               # room panorama
python export.py                                       # PNG to the page's JPEG files
```

`BPY=<python with bpy> bash render/all.sh` renders every picture at the size the page uses. It takes several hours on 4 cores and skips pictures that already exist, so it can be stopped and started again.

| Script | Views |
| --- | --- |
| `sc.py` | `front`, `jas`, `hyd`, `roof`, `rveg`, `spin` (save frames as `s%02d.png`) |
| `sci.py` with `inn.py` | `liv`, `kit`, `cut` (stair), `sto` and `st2` (cupboards below it), `bd1`, `bd2`, `bth` |
| `sc4.py` with `inn2.py` | `cg`, `cf`, `ct`, `pl`, `pk`, `pa`, `pb` |

`fac.py` holds the street front and gate, and `stair.py` the glass stair and its cupboards. The scene scripts load both.

`render/tree.js` made the tree models in `render/as/`, which are already included.

## Credits

- Car model (`render/as/car.glb`): [Car Concept](https://github.com/KhronosGroup/glTF-Sample-Assets/tree/main/Models/CarConcept), CC BY 4.0. The full credit is on the page and must stay there.
- Trees and shrubs: [ez-tree](https://github.com/dgreenheck/ez-tree), MIT, licence in `render/as/EZ-TREE-LICENSE`.

The drawings are a concept. A licensed engineer should check the structure before building.
