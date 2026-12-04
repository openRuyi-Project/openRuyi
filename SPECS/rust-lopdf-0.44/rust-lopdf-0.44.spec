# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
# SPDX-FileContributor: Jingwiw <wangjingwei@iscas.ac.cn>
#
# SPDX-License-Identifier: MulanPSL-2.0

%global crate_name lopdf
%global full_version 0.44.0
%global pkgname lopdf-0.44

Name:           rust-lopdf-0.44
Version:        0.44.0
Release:        %autorelease
Summary:        PDF document manipulation library
License:        MIT
URL:            https://github.com/J-F-Liu/lopdf
#!RemoteAsset:  sha256:5e2ec995d822e05cabc3f06d196ee43650af3fe4fe38012cacb35e0c3d113b68
Source:         https://static.crates.io/crates/%{crate_name}/%{full_version}/download#/%{name}-%{version}.tar.gz
BuildArch:      noarch
BuildSystem:    rustcrates

# Format PDF dates with the time backend; https://github.com/J-F-Liu/lopdf/commit/1efa270266b97bcdc1f77d679351c064fb88bc1b
Patch1000:      1000-fix-time-datetime.patch
# Require the corrected v3 date parser; https://github.com/time-rs/time/blob/4ae4926ee6a6b7a930c56e4e533b4606f34dc619/CHANGELOG.md
Patch2000:      2000-require-time-0.3.51.patch

BuildRequires:  rust-rpm-macros

Provides:       crate(%{pkgname}) = %{version}

Requires:       crate(aes-0.9/default) >= 0.9.0
Requires:       crate(bitflags-2/default) >= 2.13.0
Requires:       crate(cbc-0.2/default) >= 0.2.0
Requires:       crate(ecb-0.2/default) >= 0.2.0
Requires:       crate(encoding-rs-0.8/default) >= 0.8.0
Requires:       crate(flate2-1/default) >= 1.1.0
Requires:       crate(getrandom-0.4/default) >= 0.4.0
Requires:       crate(indexmap-2/default) >= 2.14.0
Requires:       crate(itoa-1/default) >= 1.0.0
Requires:       crate(log-0.4/default) >= 0.4.0
Requires:       crate(md-5-0.11/default) >= 0.11.0
Requires:       crate(nom-8/default) >= 8.0.0
Requires:       crate(rand-0.10/default) >= 0.10.0
Requires:       crate(rangemap-1/default) >= 1.7.0
Requires:       crate(sha2-0.11/default) >= 0.11.0
Requires:       crate(stringprep-0.1/default) >= 0.1.5
Requires:       crate(thiserror-2/default) >= 2.0.0
Requires:       crate(weezl-0.2/default) >= 0.2.0

%description
lopdf reads, modifies, and writes PDF documents in Rust.

%package     -n %{name}+async
Summary:        PDF document manipulation - feature "async"
Provides:       crate(%{pkgname}/async) = %{version}
Requires:       crate(%{pkgname}) = %{version}
Requires:       crate(tokio-1/fs) >= 1.0.0
Requires:       crate(tokio-1/io-util) >= 1.0.0
Requires:       crate(tokio-1/macros) >= 1.0.0
Requires:       crate(tokio-1/rt-multi-thread) >= 1.0.0

%description -n %{name}+async
This package pulls in the dependencies for the "async" feature of the lopdf
crate.

%package     -n %{name}+chrono
Summary:        PDF document manipulation - feature "chrono"
Provides:       crate(%{pkgname}/chrono) = %{version}
Requires:       crate(%{pkgname}) = %{version}
Requires:       crate(chrono-0.4/clock) >= 0.4.0
Requires:       crate(chrono-0.4/std) >= 0.4.0

%description -n %{name}+chrono
This package pulls in the dependencies for the "chrono" feature of the
lopdf crate.

%package     -n %{name}+default
Summary:        PDF document manipulation - feature "default"
Provides:       crate(%{pkgname}/default) = %{version}
Requires:       crate(%{pkgname}) = %{version}
Requires:       crate(%{pkgname}/chrono) = %{version}
Requires:       crate(%{pkgname}/jiff) = %{version}
Requires:       crate(%{pkgname}/rayon) = %{version}
Requires:       crate(%{pkgname}/time) = %{version}

%description -n %{name}+default
This package pulls in the dependencies for the "default" feature of the
lopdf crate.

%package     -n %{name}+font-embedding
Summary:        PDF document manipulation - feature "font_embedding"
Provides:       crate(%{pkgname}/font-embedding) = %{version}
Requires:       crate(%{pkgname}) = %{version}
Requires:       crate(ttf-parser-0.25/default) >= 0.25.1

%description -n %{name}+font-embedding
This package pulls in the dependencies for the "font_embedding" feature of
the lopdf crate.

%package     -n %{name}+image
Summary:        PDF document manipulation - feature "image" and 1 more
Provides:       crate(%{pkgname}/embed-image) = %{version}
Provides:       crate(%{pkgname}/image) = %{version}
Requires:       crate(%{pkgname}) = %{version}
Requires:       crate(image-0.25/default) >= 0.25.0

%description -n %{name}+image
This package pulls in the dependencies for the "image" feature of the lopdf
crate.

It also provides the "embed_image" feature.

%package     -n %{name}+jiff
Summary:        PDF document manipulation - feature "jiff"
Provides:       crate(%{pkgname}/jiff) = %{version}
Requires:       crate(%{pkgname}) = %{version}
Requires:       crate(jiff-0.2/default) >= 0.2.0

%description -n %{name}+jiff
This package pulls in the dependencies for the "jiff" feature of the lopdf
crate.

%package     -n %{name}+rayon
Summary:        PDF document manipulation - feature "rayon"
Provides:       crate(%{pkgname}/rayon) = %{version}
Requires:       crate(%{pkgname}) = %{version}
Requires:       crate(rayon-1/default) >= 1.12.0

%description -n %{name}+rayon
This package pulls in the dependencies for the "rayon" feature of the lopdf
crate.

%package     -n %{name}+serde
Summary:        PDF document manipulation - feature "serde"
Provides:       crate(%{pkgname}/serde) = %{version}
Requires:       crate(%{pkgname}) = %{version}
Requires:       crate(serde-1/default) >= 1.0.0
Requires:       crate(serde-1/derive) >= 1.0.0

%description -n %{name}+serde
This package pulls in the dependencies for the "serde" feature of the lopdf
crate.

%package     -n %{name}+time
Summary:        PDF document manipulation - feature "time"
Provides:       crate(%{pkgname}/time) = %{version}
Requires:       crate(%{pkgname}) = %{version}
Requires:       crate(time-0.3/default) >= 0.3.51
Requires:       crate(time-0.3/formatting) >= 0.3.51
Requires:       crate(time-0.3/parsing) >= 0.3.51

%description -n %{name}+time
This package pulls in the dependencies for the "time" feature of the lopdf
crate.

%package     -n %{name}+tokio
Summary:        PDF document manipulation - feature "tokio"
Provides:       crate(%{pkgname}/tokio) = %{version}
Requires:       crate(%{pkgname}) = %{version}
Requires:       crate(tokio-1/default) >= 1.0.0
Requires:       crate(tokio-1/fs) >= 1.0.0
Requires:       crate(tokio-1/io-util) >= 1.0.0

%description -n %{name}+tokio
This package pulls in the dependencies for the "tokio" feature of the lopdf
crate.

%package     -n %{name}+wasm-js
Summary:        PDF document manipulation - feature "wasm_js"
Provides:       crate(%{pkgname}/wasm-js) = %{version}
Requires:       crate(%{pkgname}) = %{version}
Requires:       crate(getrandom-0.4/wasm-js) >= 0.4.0

%description -n %{name}+wasm-js
This package pulls in the dependencies for the "wasm_js" feature of the
lopdf crate.

%files
%license LICENSE
%{_datadir}/cargo/registry/%{crate_name}-%{version}/

%changelog
%autochangelog
