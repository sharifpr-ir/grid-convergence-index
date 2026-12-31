// Grid Convergence Index, same method as python/gci.py (Celik et al., 2008).
function gci(phi, h, safety = 1.25) {
  if (phi.length !== 3 || h.length !== 3 || [...phi, ...h].some(v => !Number.isFinite(v))) throw Error("Fill in all six numbers.");
  if (!(0 < h[0] && h[0] < h[1] && h[1] < h[2])) throw Error("The fine mesh must have the most cells and the coarse mesh the fewest.");
  const r21 = h[1] / h[0], r32 = h[2] / h[1], e21 = phi[1] - phi[0], e32 = phi[2] - phi[1];
  if (e21 === 0 || e32 === 0) throw Error("Two meshes give the same result, so the order is undefined. Give more digits.");
  if (phi[0] === 0 || phi[1] === 0) throw Error("A zero result has no relative error. Use another quantity.");
  const ratio = e32 / e21, s = Math.sign(ratio), log = Math.log(Math.abs(ratio));
  let p = Math.abs(log) / Math.log(r21), order = null;
  for (let i = 0; i < 500 && order === null; i++) {
    const q = Math.log((r21 ** p - s) / (r32 ** p - s));
    if (!Number.isFinite(q)) break;
    const next = 0.5 * p + 0.5 * Math.abs(log + q) / Math.log(r21);
    if (Math.abs(next - p) < 1e-10 && next > 1e-6) order = next;
    p = next;
  }
  if (order === null) throw Error("No usable order of accuracy. The meshes are too coarse or not similar.");
  const ext = (r21 ** order * phi[0] - phi[1]) / (r21 ** order - 1);
  return {
    r21, r32, order, ext, monotonic: s > 0,
    fine: 100 * safety * Math.abs(e21 / phi[0]) / (r21 ** order - 1),
    medium: 100 * safety * Math.abs(e32 / phi[1]) / (r32 ** order - 1),
  };
}
if (typeof module !== "undefined") module.exports = { gci };
