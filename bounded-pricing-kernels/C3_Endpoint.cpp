// C3_Endpoint.cpp
// Numerical estimate of C_3(M_3) by the Larsson-Ruf curve-shortening flow.
// C++17, standard library only. Example commands:
//   g++ -O3 -std=c++17 C3_Endpoint.cpp -o c3_endpoint
//   ./c3_endpoint 128 4000 128
//   ./c3_endpoint 256 16000 256
//   ./c3_endpoint 384 24000 384
// Arguments: angular intervals, time steps, quadrature levels, optional
// time-grid exponent (default 1.65), optional cutoff fraction (default 0.97).
//
// The equilateral triangle is centered at the origin. Let tau = M - t,
// where M = sqrt(3)/(2*pi) and t is the martingale trace clock. The squared
// radius y of the flow at angle theta satisfies
//   y_tau = (atan(y_theta/(2*y)))_theta - 1.
// On the symmetry wedge [0,pi/3], y(0,theta) = sec(theta)^2/6.
// Both endpoints reflect. We take implicit finite-volume steps with Newton
// iteration. The trapezoidal area divided by pi is normalized initially to M.
//
// For threshold a, the angular survival probability v satisfies
//   v_tau = (v_thetatheta - y_theta*v_theta/y)/(2*(y+y_theta^2/(4*y))),
// where y < a. Impose v = 0 on the moving absorption boundary y = a,
// v(0,theta) = 1 where y(0,theta) < a, and reflection at unabsorbed ends.
// Use backward Euler with linear interpolation of the absorbing boundary.
// Since the level sets are nested the unabsorbed interval expands in tau.
//
// The endpoint value is 1/6 plus the integral over a in [1/6,2/3] of
// the peak tail probability 1-v. Midpoint quadrature is applied after
// a = sec(beta)^2/6. Near collapse, average over the wedge instead of
// integrating to the singular time M. The range of v across the wedge
// diagnoses angular mixing. The unabsorbed equation with initial value
// y(0,theta) should recover E|X_M|^2 = M and provides an independent check.
// These are numerical diagnostics, not a proof of an error bound.

#include <algorithm>
#include <cmath>
#include <iomanip>
#include <iostream>
#include <numeric>
#include <stdexcept>
#include <string>
#include <vector>

using Vector = std::vector<double>;

static void solve_tridiagonal(const Vector& lower, const Vector& diagonal,
                              Vector& upper, Vector& rhs) {
    double pivot = diagonal[0];
    rhs[0] /= pivot;
    for (int i = 1; i < static_cast<int>(rhs.size()); ++i) {
        upper[i - 1] /= pivot;
        pivot = diagonal[i] - lower[i] * upper[i - 1];
        rhs[i] = (rhs[i] - lower[i] * rhs[i - 1]) / pivot;
    }
    for (int i = static_cast<int>(rhs.size()) - 2; i >= 0; --i) {
        rhs[i] -= upper[i] * rhs[i + 1];
    }
}

static double angular_mean(const Vector& x) {
    return (std::accumulate(x.begin(), x.end(), 0.0)
            - 0.5 * (x.front() + x.back())) / (x.size() - 1);
}

static void shrink(Vector& y, double h, double dt) {
    const int n = static_cast<int>(y.size()) - 1;
    const Vector old = y;
    Vector lower(n + 1), diagonal(n + 1), upper(n + 1), rhs(n + 1);
    for (int iteration = 0; iteration < 30; ++iteration) {
        std::fill(diagonal.begin(), diagonal.end(), 1.0);
        for (int k = 0; k <= n; ++k) rhs[k] = old[k] - y[k] - dt;
        for (int k = 0; k < n; ++k) {
            const double a = y[k], b = y[k + 1];
            const double z = (b - a) / (h * (a + b));
            const double flux = dt / h * std::atan(z);
            const double df = dt / (h * h) * (2 / (1 + z * z))
                            / ((a + b) * (a + b));
            // Half-cell volumes at the ends implement zero boundary flux.
            const double left = k == 0 ? 2 : 1;
            const double right = k == n - 1 ? 2 : 1;
            rhs[k] += left * flux;
            rhs[k + 1] -= right * flux;
            diagonal[k] += left * df * b;
            upper[k] = -left * df * a;
            lower[k + 1] = -right * df * b;
            diagonal[k + 1] += right * df * a;
        }
        solve_tridiagonal(lower, diagonal, upper, rhs);
        double correction = 0.0;
        for (int k = 0; k <= n; ++k) {
            correction = std::max(correction, std::abs(rhs[k]));
            y[k] += rhs[k];
            if (!(y[k] > 0)) throw std::runtime_error("Nonpositive squared radius");
        }
        if (correction < 1e-14) return;
    }
    throw std::runtime_error("Newton iteration did not converge");
}

static void advance(std::vector<Vector>& data, const Vector& levels,
                    const Vector& y, double h, double dt) {
    const int n = static_cast<int>(y.size()) - 1;
    Vector lower(n + 1), pivot_inverse(n + 1), upper_scaled(n + 1);
    Vector diffusion(n + 1), drift(n + 1);
    // Elimination through each common prefix is independent of the level.
    for (int k = 0; k <= n; ++k) {
        const double g = (k == 0 || k == n) ? 0 : (y[k + 1] - y[k - 1]) / (2 * h);
        const double d = dt / (2 * (y[k] + g * g / (4 * y[k])) * h * h);
        const double b = -d * h * g / y[k];
        diffusion[k] = d;
        drift[k] = b;
        lower[k] = k == n ? -2 * d : -d + b / 2;
        const double upper = k == 0 ? -2 * d : -d - b / 2;
        const double correction = k == 0 ? 0 : lower[k] * upper_scaled[k - 1];
        pivot_inverse[k] = 1 / (1 + 2 * d - correction);
        upper_scaled[k] = upper * pivot_inverse[k];
    }
    for (int j = 0; j < static_cast<int>(data.size()); ++j) {
        Vector& v = data[j];
        const int last = static_cast<int>(
            std::lower_bound(y.begin(), y.end(), levels[j]) - y.begin()) - 1;
        if (last < 0) {
            std::fill(v.begin(), v.end(), 0.0);
            continue;
        }
        for (int k = 0; k < last; ++k) {
            const double prev = k == 0 ? 0 : lower[k] * v[k - 1];
            v[k] = (v[k] - prev) * pivot_inverse[k];
        }
        if (last == n) {
            v[n] = (v[n] - lower[n] * v[n - 1]) * pivot_inverse[n];
        } else {
            // Distance to the zero Dirichlet boundary in grid units.
            const int k = last;
            const double s = std::max(1e-10, (levels[j] - y[k]) / (y[k + 1] - y[k]));
            const double lap = 2 * diffusion[k] / (1 + s);
            const double lo = -lap + drift[k] * s / (1 + s);
            const double hi = -lap / s - drift[k] / (s * (1 + s));
            if (k == 0) {
                v[0] /= 1 + 2 * diffusion[0] / (s * s);
            } else {
                v[k] = (v[k] - lo * v[k - 1]) / (1 - lo - hi - lo * upper_scaled[k - 1]);
            }
            std::fill(v.begin() + last + 1, v.end(), 0.0);
        }
        for (int k = last - 1; k >= 0; --k) v[k] -= upper_scaled[k] * v[k + 1];
    }
}

int main(int argc, char** argv) {
    try {
        const int n = argc > 1 ? std::stoi(argv[1]) : 128;
        const int m = argc > 2 ? std::stoi(argv[2]) : 4000;
        const int q = argc > 3 ? std::stoi(argv[3]) : 128;
        const double exponent = argc > 4 ? std::stod(argv[4]) : 1.65;
        const double cutoff = argc > 5 ? std::stod(argv[5]) : 0.97;
        if (argc > 6 || n < 4 || m < 10 || q < 2 || !(exponent > 0)
            || !(cutoff > 0 && cutoff < 1)) {
            throw std::invalid_argument("Usage: c3_endpoint [n>=4 m>=10 q>=2 exponent>0 cutoff_in_(0,1)]");
        }
        const double pi = std::acos(-1.0), M = std::sqrt(3.0) / (2 * pi);
        const double wedge = pi / 3, h = wedge / n, floor = 1.0 / 6;
        Vector y(n + 1), levels(q + 1), weights(q);
        for (int k = 0; k <= n; ++k) y[k] = floor / std::pow(std::cos(k * h), 2);
        const double factor = M / angular_mean(y);
        for (double& value : y) value *= factor;
        std::vector<Vector> data(q + 1, Vector(n + 1));
        for (int j = 0; j < q; ++j) {
            const double beta = (j + 0.5) / q * wedge;
            levels[j] = floor / std::pow(std::cos(beta), 2);
            weights[j] = 2 * levels[j] * std::tan(beta) * wedge / q;
            for (int k = 0; k <= n; ++k) data[j][k] = k * h < beta ? 1 : 0;
        }
        // The extra row is the unabsorbed terminal-moment check.
        levels[q] = 1.0;
        data[q] = y;
        double previous = 0;
        for (int i = 1; i <= m; ++i) {
            const double tau = cutoff * M * std::pow(static_cast<double>(i) / m, exponent);
            shrink(y, h, tau - previous);
            advance(data, levels, y, h, tau - previous);
            previous = tau;
        }
        double C = floor, max_range = 0;
        for (int j = 0; j < q; ++j) {
            C += (1 - angular_mean(data[j])) * weights[j];
            const auto extrema = std::minmax_element(data[j].begin(), data[j].end());
            max_range = std::max(max_range, *extrema.second - *extrema.first);
        }
        std::cout << std::setprecision(12)
                  << "Angular intervals = " << n << ", time steps = " << m
                  << ", levels = " << q << ", exponent = " << exponent
                  << ", cutoff fraction = " << cutoff << '\n'
                  << "M_3 = " << M << '\n'
                  << "Estimated C_3(M_3) = " << C << '\n'
                  << "Estimated expected peak H = " << C + 1.0 / 3 << '\n'
                  << "Terminal moment error = " << angular_mean(data[q]) - M << '\n'
                  << "Maximum angular survival range at cutoff = " << max_range << '\n'
                  << "Area identity error = " << angular_mean(y) - M + previous << '\n';
    } catch (const std::exception& e) {
        std::cerr << e.what() << '\n';
        return 1;
    }
    return 0;
}
