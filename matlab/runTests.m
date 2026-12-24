% Quick checks. Run from any folder.
addpath(fileparts(mfilename('fullpath')));

% The three sample columns of Celik et al. (2008), Table 1.
a = gci([6.063 5.972 5.863], 1 ./ sqrt([18000 8000 4500]));
assert(abs(a.order - 1.53) < 0.01 && abs(a.phiExt - 6.1685) < 1e-3);
assert(abs(100 * a.gciFine - 2.2) < 0.05);
h = 1 ./ sqrt([18000 4500 980]);
b = gci([10.7880 10.7250 10.6050], h);
assert(abs(b.order - 0.75) < 0.01 && abs(b.phiExt - 10.8801) < 1e-3);
assert(abs(100 * b.gciFine - 1.1) < 0.05 && strcmp(b.type, 'monotonic'));
c = gci([6.0042 5.9624 6.0909], h);
assert(abs(c.order - 1.51) < 0.01 && abs(c.phiExt - 6.0269) < 1e-3);
assert(abs(100 * c.gciFine - 0.5) < 0.05 && strcmp(c.type, 'oscillatory'));

% A second-order rule on a smooth function.
n = [40 20 10];
v = arrayfun(@(m) trapz(linspace(0, pi, m + 1), sin(linspace(0, pi, m + 1))), n);
d = gci(v, 1 ./ n);
assert(abs(d.order - 2) < 0.02 && abs(d.phiExt - 2) < 1e-4);

% Bad input must stop with an error.
ids = {};
bad = {{[1 1 2], [1 2 4]}, {[1 2 3], [4 2 1]}, {[1 2], [1 2]}};
for k = 1:numel(bad)
    try
        gci(bad{k}{:});
    catch err
        ids{end + 1} = err.identifier; %#ok<SAGROW>
    end
end
assert(numel(ids) == numel(bad));
disp('All tests passed.');
