% Grid study of a quantity with a known value: the integral of sin(x) on [0, pi].
cells = [40 20 10];
phi = zeros(1, 3);
for k = 1:3
    x = linspace(0, pi, cells(k) + 1);
    phi(k) = trapz(x, sin(x));
end
out = gci(phi, 1 ./ cells);
fprintf('Observed order     : %.3f\n', out.order);
fprintf('Extrapolated value : %.6f (exact 2)\n', out.phiExt);
fprintf('GCI, fine grid     : %.4f %%\n', 100 * out.gciFine);
fprintf('True error, fine   : %.4f %%\n', 100 * abs(phi(1) - 2) / 2);
