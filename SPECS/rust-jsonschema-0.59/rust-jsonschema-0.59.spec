# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
#
# SPDX-License-Identifier: MulanPSL-2.0

%global crate_name jsonschema
%global full_version 0.59.0
%global pkgname jsonschema-0.59

Name:           rust-jsonschema-0.59
Version:        0.59.0
Release:        %autorelease
Summary:        Rust crate "jsonschema"
License:        MIT
URL:            https://github.com/Stranger6667/jsonschema
#!RemoteAsset:  sha256:1b320ad34c177093d21622edc9215bb608294c2333ff296672c0c8265a5ee60c
Source:         https://static.crates.io/crates/%{crate_name}/%{full_version}/download#/%{name}-%{version}.tar.gz
BuildArch:      noarch
BuildSystem:    rustcrates

BuildRequires:  rust-rpm-macros

Requires:       crate(ahash-0.8/default) >= 0.8.0
Requires:       crate(ahash-0.8/serde) >= 0.8.0
Requires:       crate(bytecount-0.6/default) >= 0.6.0
Requires:       crate(bytecount-0.6/runtime-dispatch-simd) >= 0.6.0
Requires:       crate(data-encoding-2/default) >= 2.9.0
Requires:       crate(email-address-0.2/default) >= 0.2.9
Requires:       crate(fancy-regex-0.19/default) >= 0.19.0
Requires:       crate(fraction-0.17/with-bigint) >= 0.17.0
Requires:       crate(getrandom-0.3/default) >= 0.3.4
Requires:       crate(getrandom-0.3/wasm-js) >= 0.3.4
Requires:       crate(itoa-1/default) >= 1.0.0
Requires:       crate(jsonschema-regex-0.59/default) >= 0.59.0
Requires:       crate(jsonschema-value-0.59/default) >= 0.59.0
Requires:       crate(num-cmp-0.1/default) >= 0.1.0
Requires:       crate(num-traits-0.2/default) >= 0.2.19
Requires:       crate(percent-encoding-2/default) >= 2.3.0
Requires:       crate(referencing-0.59/default) >= 0.59.0
Requires:       crate(regex-1/default) >= 1.11.1
Requires:       crate(serde-1/default) >= 1.0.0
Requires:       crate(serde-1/derive) >= 1.0.0
Requires:       crate(serde-json-1/default) >= 1.0.0
Requires:       crate(serde-json-1/float-roundtrip) >= 1.0.0
Requires:       crate(strum-0.28/default) >= 0.28.0
Requires:       crate(strum-0.28/derive) >= 0.28.0
Requires:       crate(unicode-general-category-1/default) >= 1.1.0
Requires:       crate(uuid-simd-0.8/detect) >= 0.8.0
Requires:       crate(uuid-simd-0.8/std) >= 0.8.0

Provides:       crate(%{pkgname}) = %{version}
Provides:       crate(%{pkgname}/resolve-file) = %{version}

%description
Source code for takopackized Rust crate "jsonschema"

%package     -n %{name}+arbitrary-precision
Summary:        JSON schema validaton library - feature "arbitrary-precision"
Requires:       crate(%{pkgname}) = %{version}
Requires:       crate(jsonschema-macros-0.59/arbitrary-precision) >= 0.59.0
Requires:       crate(jsonschema-value-0.59/arbitrary-precision) >= 0.59.0
Requires:       crate(num-bigint-0.4/default) >= 0.4.0
Requires:       crate(serde-json-1/arbitrary-precision) >= 1.0.0
Requires:       crate(serde-json-1/float-roundtrip) >= 1.0.0
Provides:       crate(%{pkgname}/arbitrary-precision) = %{version}

%description -n %{name}+arbitrary-precision
This metapackage enables feature "arbitrary-precision" for the Rust jsonschema crate, by pulling in any additional dependencies needed by that feature.

%package     -n %{name}+conformance
Summary:        JSON schema validaton library - feature "conformance"
Requires:       crate(%{pkgname}) = %{version}
Requires:       crate(jsonschema-value-0.59/conformance) >= 0.59.0
Provides:       crate(%{pkgname}/conformance) = %{version}

%description -n %{name}+conformance
This metapackage enables feature "conformance" for the Rust jsonschema crate, by pulling in any additional dependencies needed by that feature.

%package     -n %{name}+default
Summary:        JSON schema validaton library - feature "default"
Requires:       crate(%{pkgname}) = %{version}
Requires:       crate(%{pkgname}/idna) = %{version}
Requires:       crate(%{pkgname}/resolve-file) = %{version}
Requires:       crate(%{pkgname}/resolve-http) = %{version}
Requires:       crate(%{pkgname}/tls-aws-lc-rs) = %{version}
Provides:       crate(%{pkgname}/default) = %{version}

%description -n %{name}+default
This metapackage enables feature "default" for the Rust jsonschema crate, by pulling in any additional dependencies needed by that feature.

%package     -n %{name}+idna
Summary:        JSON schema validaton library - feature "idna"
Requires:       crate(%{pkgname}) = %{version}
Requires:       crate(idna-1/default) >= 1.0.2
Provides:       crate(%{pkgname}/idna) = %{version}

%description -n %{name}+idna
This metapackage enables feature "idna" for the Rust jsonschema crate, by pulling in any additional dependencies needed by that feature.

%package     -n %{name}+jsonb
Summary:        JSON schema validaton library - feature "jsonb"
Requires:       crate(%{pkgname}) = %{version}
Requires:       crate(jsonschema-value-0.59/jsonb) >= 0.59.0
Provides:       crate(%{pkgname}/jsonb) = %{version}

%description -n %{name}+jsonb
This metapackage enables feature "jsonb" for the Rust jsonschema crate, by pulling in any additional dependencies needed by that feature.

%package     -n %{name}+macros
Summary:        JSON schema validaton library - feature "macros"
Requires:       crate(%{pkgname}) = %{version}
Requires:       crate(jsonschema-macros-0.59/default) >= 0.59.0
Requires:       crate(jsonschema-macros-0.59/float-roundtrip) >= 0.59.0
Requires:       crate(jsonschema-value-0.59/macros) >= 0.59.0
Provides:       crate(%{pkgname}/macros) = %{version}

%description -n %{name}+macros
This metapackage enables feature "macros" for the Rust jsonschema crate, by pulling in any additional dependencies needed by that feature.

%package     -n %{name}+magnus
Summary:        JSON schema validaton library - feature "magnus"
Requires:       crate(%{pkgname}) = %{version}
Requires:       crate(jsonschema-value-0.59/magnus) >= 0.59.0
Requires:       crate(magnus-0.9/default) >= 0.9.0
Requires:       crate(magnus-0.9/rb-sys) >= 0.9.0
Provides:       crate(%{pkgname}/magnus) = %{version}

%description -n %{name}+magnus
This metapackage enables feature "magnus" for the Rust jsonschema crate, by pulling in any additional dependencies needed by that feature.

%package     -n %{name}+pyo3
Summary:        JSON schema validaton library - feature "pyo3"
Requires:       crate(%{pkgname}) = %{version}
Requires:       crate(jsonschema-value-0.59/pyo3) >= 0.59.0
Requires:       crate(pyo3-0.29/default) >= 0.29.0
Provides:       crate(%{pkgname}/pyo3) = %{version}

%description -n %{name}+pyo3
This metapackage enables feature "pyo3" for the Rust jsonschema crate, by pulling in any additional dependencies needed by that feature.

%package     -n %{name}+reqwest
Summary:        JSON schema validaton library - feature "reqwest"
Requires:       crate(%{pkgname}) = %{version}
Requires:       crate(reqwest-0.13/blocking) >= 0.13.0
Requires:       crate(reqwest-0.13/http2) >= 0.13.0
Requires:       crate(reqwest-0.13/json) >= 0.13.0
Requires:       crate(reqwest-0.13/rustls-no-provider) >= 0.13.0
Provides:       crate(%{pkgname}/reqwest) = %{version}

%description -n %{name}+reqwest
This metapackage enables feature "reqwest" for the Rust jsonschema crate, by pulling in any additional dependencies needed by that feature.

%package     -n %{name}+resolve-async
Summary:        JSON schema validaton library - feature "resolve-async"
Requires:       crate(%{pkgname}) = %{version}
Requires:       crate(%{pkgname}/reqwest) = %{version}
Requires:       crate(async-trait-0.1/default) >= 0.1.86
Requires:       crate(referencing-0.59/retrieve-async) >= 0.59.0
Requires:       crate(tokio-1/rt) >= 1.0.0
Provides:       crate(%{pkgname}/resolve-async) = %{version}

%description -n %{name}+resolve-async
This metapackage enables feature "resolve-async" for the Rust jsonschema crate, by pulling in any additional dependencies needed by that feature.

%package     -n %{name}+resolve-http
Summary:        JSON schema validaton library - feature "resolve-http"
Requires:       crate(%{pkgname}) = %{version}
Requires:       crate(%{pkgname}/reqwest) = %{version}
Requires:       crate(rustls-0.23/std) >= 0.23.0
Requires:       crate(rustls-0.23/tls12) >= 0.23.0
Provides:       crate(%{pkgname}/resolve-http) = %{version}

%description -n %{name}+resolve-http
This metapackage enables feature "resolve-http" for the Rust jsonschema crate, by pulling in any additional dependencies needed by that feature.

%package     -n %{name}+tls-aws-lc-rs
Summary:        JSON schema validaton library - feature "tls-aws-lc-rs"
Requires:       crate(%{pkgname}) = %{version}
Requires:       crate(rustls-0.23/aws-lc-rs) >= 0.23.0
Requires:       crate(rustls-0.23/std) >= 0.23.0
Requires:       crate(rustls-0.23/tls12) >= 0.23.0
Provides:       crate(%{pkgname}/tls-aws-lc-rs) = %{version}

%description -n %{name}+tls-aws-lc-rs
This metapackage enables feature "tls-aws-lc-rs" for the Rust jsonschema crate, by pulling in any additional dependencies needed by that feature.

%package     -n %{name}+tls-ring
Summary:        JSON schema validaton library - feature "tls-ring"
Requires:       crate(%{pkgname}) = %{version}
Requires:       crate(rustls-0.23/ring) >= 0.23.0
Requires:       crate(rustls-0.23/std) >= 0.23.0
Requires:       crate(rustls-0.23/tls12) >= 0.23.0
Provides:       crate(%{pkgname}/tls-ring) = %{version}

%description -n %{name}+tls-ring
This metapackage enables feature "tls-ring" for the Rust jsonschema crate, by pulling in any additional dependencies needed by that feature.

%files
%{_datadir}/cargo/registry/%{crate_name}-%{version}/

%changelog
%autochangelog
