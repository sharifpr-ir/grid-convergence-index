function out = gci(phi, h, Fs)
%GCI Grid Convergence Index from three grids.
%   out = GCI(phi, h) takes one result on three grids, FINE GRID FIRST, and
%   the representative cell sizes h of the same grids. Only the ratios of h
%   matter, so h = 1./N works for 1D grids with N cells.
%   out = GCI(phi, h, Fs) changes the safety factor (default 1.25).
%
%   Fields of out:
%     r21, r32   refinement ratios
%     order      observed order of accuracy
%     type       'monotonic' or 'oscillatory'
%     phiExt     extrapolated value
%     ea21       relative difference of the two finer grids
%     eExt21     relative error of the fine grid against phiExt
%     gciFine    GCI of the fine grid, as a fraction
%     gciMedium  GCI of the medium grid, as a fraction
%
%   Example:
%     out = gci([6.063 5.972 5.863], [1 1.5 2]);
%     fprintf('p = %.2f, GCI = %.1f %%\n', out.order, 100*out.gciFine)
%
%   Method: Celik et al., J. Fluids Eng. 130 (2008) 078001.
if nargin < 3
    Fs = 1.25;
end
if numel(phi) ~= 3 || numel(h) ~= 3
    error('gci:size', 'Give exactly three results and three cell sizes.');
end
if any(h <= 0) || h(2) <= h(1) || h(3) <= h(2)
    error('gci:order', 'Cell sizes must be positive and go from fine to coarse.');
end

r21 = h(2) / h(1);
r32 = h(3) / h(2);
e21 = phi(2) - phi(1);
e32 = phi(3) - phi(2);
if e21 == 0 || e32 == 0
    error('gci:equal', 'Two grids give the same result, so the order is undefined.');
end
if phi(1) == 0 || phi(2) == 0
    error('gci:zero', 'A zero result has no relative error. Use another quantity.');
end
if min(r21, r32) < 1.3
    warning('gci:ratio', 'A refinement ratio is below 1.3; the order may be unreliable.');
end

s = sign(e32 / e21);
base = log(abs(e32 / e21));
p = abs(base) / log(r21);
converged = false;
for k = 1:500
    q = log((r21^p - s) / (r32^p - s));
    pNew = 0.5 * p + 0.5 * abs(base + q) / log(r21);
    converged = abs(pNew - p) < 1e-10;
    p = pNew;
    if converged || ~isfinite(p)
        break
    end
end
if ~converged || p < 1e-6
    error('gci:noOrder', 'No usable order of accuracy. The grids are too coarse or not similar.');
end

phiExt = (r21^p * phi(1) - phi(2)) / (r21^p - 1);
types = {'oscillatory', 'monotonic'};
out.r21 = r21;
out.r32 = r32;
out.order = p;
out.type = types{(s > 0) + 1};
out.phiExt = phiExt;
out.ea21 = abs(e21 / phi(1));
out.eExt21 = abs((phiExt - phi(1)) / phiExt);
out.gciFine = Fs * out.ea21 / (r21^p - 1);
out.gciMedium = Fs * abs(e32 / phi(2)) / (r32^p - 1);
end
