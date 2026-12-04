# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
#
# SPDX-License-Identifier: MulanPSL-2.0

%global crate_name jsonschema-value
%global full_version 0.59.0
%global pkgname jsonschema-value-0.59

Name:           rust-jsonschema-value-0.59
Version:        0.59.0
Release:        %autorelease
Summary:        Rust crate "jsonschema-value"
License:        MIT
URL:            https://github.com/Stranger6667/jsonschema
#!RemoteAsset:  sha256:e5a7550a7a84787e715ead0b47e01fa8c6bb7c3413630f91a8f2094c06c2078a
Source:         https://static.crates.io/crates/%{crate_name}/%{full_version}/download#/%{name}-%{version}.tar.gz
BuildArch:      noarch
BuildSystem:    rustcrates

BuildRequires:  rust-rpm-macros

Requires:       crate(ahash-0.8/default) >= 0.8.0
Requires:       crate(ahash-0.8/serde) >= 0.8.0
Requires:       crate(fraction-0.17/with-bigint) >= 0.17.0
Requires:       crate(getrandom-0.3/default) >= 0.3.4
Requires:       crate(getrandom-0.3/wasm-js) >= 0.3.4
Requires:       crate(num-cmp-0.1/default) >= 0.1.0
Requires:       crate(num-traits-0.2/default) >= 0.2.19
Requires:       crate(serde-json-1/default) >= 1.0.0
Requires:       crate(serde-json-1/float-roundtrip) >= 1.0.0
Requires:       crate(zmij-1/default) >= 1.0.23

Provides:       crate(%{pkgname}) = %{version}
Provides:       crate(%{pkgname}/conformance) = %{version}
Provides:       crate(%{pkgname}/macros) = %{version}

%description
Source code for takopackized Rust crate "jsonschema-value"

%package     -n %{name}+arbitrary-precision
Summary:        JSON value representations and semantics shared by the jsonschema validator and its bindings - feature "arbitrary-precision"
Requires:       crate(%{pkgname}) = %{version}
Requires:       crate(num-bigint-0.4/default) >= 0.4.0
Requires:       crate(serde-json-1/arbitrary-precision) >= 1.0.0
Requires:       crate(serde-json-1/float-roundtrip) >= 1.0.0
Provides:       crate(%{pkgname}/arbitrary-precision) = %{version}

%description -n %{name}+arbitrary-precision
This metapackage enables feature "arbitrary-precision" for the Rust jsonschema-value crate, by pulling in any additional dependencies needed by that feature.

%package     -n %{name}+magnus
Summary:        JSON value representations and semantics shared by the jsonschema validator and its bindings - feature "magnus"
Requires:       crate(%{pkgname}) = %{version}
Requires:       crate(magnus-0.9/default) >= 0.9.0
Requires:       crate(magnus-0.9/rb-sys) >= 0.9.0
Requires:       crate(rb-sys-0.9/default) >= 0.9.0
Provides:       crate(%{pkgname}/magnus) = %{version}

%description -n %{name}+magnus
This metapackage enables feature "magnus" for the Rust jsonschema-value crate, by pulling in any additional dependencies needed by that feature.

%package     -n %{name}+magnus-tests
Summary:        JSON value representations and semantics shared by the jsonschema validator and its bindings - feature "magnus-tests"
Requires:       crate(%{pkgname}) = %{version}
Requires:       crate(%{pkgname}/magnus) = %{version}
Requires:       crate(magnus-0.9/embed) >= 0.9.0
Requires:       crate(magnus-0.9/rb-sys) >= 0.9.0
Provides:       crate(%{pkgname}/magnus-tests) = %{version}

%description -n %{name}+magnus-tests
This metapackage enables feature "magnus-tests" for the Rust jsonschema-value crate, by pulling in any additional dependencies needed by that feature.

%package     -n %{name}+pyo3
Summary:        JSON value representations and semantics shared by the jsonschema validator and its bindings - feature "pyo3"
Requires:       crate(%{pkgname}) = %{version}
Requires:       crate(pyo3-0.29/default) >= 0.29.0
Requires:       crate(pyo3-build-config-0.29/default) >= 0.29.0
Provides:       crate(%{pkgname}/pyo3) = %{version}

%description -n %{name}+pyo3
This metapackage enables feature "pyo3" for the Rust jsonschema-value crate, by pulling in any additional dependencies needed by that feature.

%package     -n %{name}+pyo3-tests
Summary:        JSON value representations and semantics shared by the jsonschema validator and its bindings - feature "pyo3-tests"
Requires:       crate(%{pkgname}) = %{version}
Requires:       crate(%{pkgname}/pyo3) = %{version}
Requires:       crate(pyo3-0.29/auto-initialize) >= 0.29.0
Provides:       crate(%{pkgname}/pyo3-tests) = %{version}

%description -n %{name}+pyo3-tests
This metapackage enables feature "pyo3-tests" for the Rust jsonschema-value crate, by pulling in any additional dependencies needed by that feature.

%package     -n %{name}+serde-json
Summary:        JSON value representations and semantics shared by the jsonschema validator and its bindings - feature "serde_json" and 3 more
Requires:       crate(%{pkgname}) = %{version}
Requires:       crate(bytecount-0.6/default) >= 0.6.0
Requires:       crate(bytecount-0.6/runtime-dispatch-simd) >= 0.6.0
Provides:       crate(%{pkgname}/default) = %{version}
Provides:       crate(%{pkgname}/jsonb) = %{version}
Provides:       crate(%{pkgname}/jsonb-testkit) = %{version}
Provides:       crate(%{pkgname}/serde-json) = %{version}

%description -n %{name}+serde-json
This metapackage enables feature "serde_json" for the Rust jsonschema-value crate, by pulling in any additional dependencies needed by that feature.

Additionally, this package also provides the "default", "jsonb", and "jsonb-testkit" features.

%files
%{_datadir}/cargo/registry/%{crate_name}-%{version}/

%changelog
%autochangelog
