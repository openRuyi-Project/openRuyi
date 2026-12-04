# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
#
# SPDX-License-Identifier: MulanPSL-2.0

%global crate_name time
%global full_version 0.3.55
%global pkgname time-0.3

Name:           rust-time-0.3
Version:        0.3.55
Release:        %autorelease
Summary:        Date and time types for Rust
License:        MIT OR Apache-2.0
URL:            https://time-rs.github.io
VCS:            git:https://github.com/time-rs/time.git
#!RemoteAsset:  sha256:cdb87b95ec50ddfa440816d227a17b2ccbdda963a316a727fda0fc4334f7d134
Source:         https://static.crates.io/crates/%{crate_name}/%{full_version}/download#/%{name}-%{version}.tar.gz
BuildArch:      noarch
BuildSystem:    rustcrates

BuildRequires:  rust-rpm-macros

Provides:       crate(%{pkgname}) = %{version}

Requires:       crate(deranged-0.5/default) >= 0.5.8
Requires:       crate(num-conv-0.2/default) >= 0.2.2
Requires:       crate(powerfmt-0.2) >= 0.2.0
Requires:       crate(time-core-0.1/default) >= 0.1.9

%description
The time crate provides dates, times, UTC offsets, and durations. It
supports date and time formatting and parsing through optional features.

%package     -n %{name}+alloc
Summary:        Date and time library - feature "alloc" and 2 more
Provides:       crate(%{pkgname}/alloc) = %{version}
Provides:       crate(%{pkgname}/default) = %{version}
Provides:       crate(%{pkgname}/std) = %{version}
Requires:       crate(%{pkgname}) = %{version}
Requires:       crate(serde-core-1/alloc) >= 1.0.220

%description -n %{name}+alloc
This package pulls in the dependencies for the "alloc" feature of the time
crate.

It also provides the "default" and "std" features.

%package     -n %{name}+formatting
Summary:        Date and time library - feature "formatting"
Provides:       crate(%{pkgname}/formatting) = %{version}
Requires:       crate(%{pkgname}) = %{version}
Requires:       crate(%{pkgname}/std) = %{version}
Requires:       crate(time-macros-0.2/formatting) >= 0.2.32

%description -n %{name}+formatting
This package pulls in the dependencies for the "formatting" feature of the
time crate.

%package     -n %{name}+large-dates
Summary:        Date and time library - feature "large-dates"
Provides:       crate(%{pkgname}/large-dates) = %{version}
Requires:       crate(%{pkgname}) = %{version}
Requires:       crate(time-core-0.1/large-dates) >= 0.1.9
Requires:       crate(time-macros-0.2/large-dates) >= 0.2.32

%description -n %{name}+large-dates
This package pulls in the dependencies for the "large-dates" feature of the
time crate.

%package     -n %{name}+local-offset
Summary:        Date and time library - feature "local-offset"
Provides:       crate(%{pkgname}/local-offset) = %{version}
Requires:       crate(%{pkgname}) = %{version}
Requires:       crate(%{pkgname}/std) = %{version}
Requires:       crate(libc-0.2/default) >= 0.2.98
Requires:       crate(num-threads-0.1/default) >= 0.1.2

%description -n %{name}+local-offset
This package pulls in the dependencies for the "local-offset" feature of
the time crate.

%package     -n %{name}+macros
Summary:        Date and time library - feature "macros"
Provides:       crate(%{pkgname}/macros) = %{version}
Requires:       crate(%{pkgname}) = %{version}
Requires:       crate(time-macros-0.2/default) >= 0.2.32

%description -n %{name}+macros
This package pulls in the dependencies for the "macros" feature of the time
crate.

%package     -n %{name}+parsing
Summary:        Date and time library - feature "parsing"
Provides:       crate(%{pkgname}/parsing) = %{version}
Requires:       crate(%{pkgname}) = %{version}
Requires:       crate(time-macros-0.2/parsing) >= 0.2.32

%description -n %{name}+parsing
This package pulls in the dependencies for the "parsing" feature of the
time crate.

%package     -n %{name}+quickcheck
Summary:        Date and time library - feature "quickcheck"
Provides:       crate(%{pkgname}/quickcheck) = %{version}
Requires:       crate(%{pkgname}) = %{version}
Requires:       crate(%{pkgname}/alloc) = %{version}
Requires:       crate(deranged-0.5/quickcheck) >= 0.5.8
Requires:       crate(quickcheck-1) >= 1.0.3

%description -n %{name}+quickcheck
This package pulls in the dependencies for the "quickcheck" feature of the
time crate.

%package     -n %{name}+rand
Summary:        Date and time library - feature "rand"
Provides:       crate(%{pkgname}/rand) = %{version}
Requires:       crate(%{pkgname}) = %{version}
Requires:       crate(%{pkgname}/rand010) = %{version}
Requires:       crate(%{pkgname}/rand08) = %{version}
Requires:       crate(%{pkgname}/rand09) = %{version}

%description -n %{name}+rand
This package pulls in the dependencies for the "rand" feature of the time
crate.

%package     -n %{name}+rand010
Summary:        Date and time library - feature "rand010"
Provides:       crate(%{pkgname}/rand010) = %{version}
Requires:       crate(%{pkgname}) = %{version}
Requires:       crate(deranged-0.5/rand010) >= 0.5.8
Requires:       crate(rand-0.10) >= 0.10.1

%description -n %{name}+rand010
This package pulls in the dependencies for the "rand010" feature of the
time crate.

%package     -n %{name}+rand08
Summary:        Date and time library - feature "rand08"
Provides:       crate(%{pkgname}/rand08) = %{version}
Requires:       crate(%{pkgname}) = %{version}
Requires:       crate(deranged-0.5/rand08) >= 0.5.8
Requires:       crate(rand-0.8) >= 0.8.6

%description -n %{name}+rand08
This package pulls in the dependencies for the "rand08" feature of the time
crate.

%package     -n %{name}+rand09
Summary:        Date and time library - feature "rand09"
Provides:       crate(%{pkgname}/rand09) = %{version}
Requires:       crate(%{pkgname}) = %{version}
Requires:       crate(deranged-0.5/rand09) >= 0.5.8
Requires:       crate(rand-0.9) >= 0.9.4

%description -n %{name}+rand09
This package pulls in the dependencies for the "rand09" feature of the time
crate.

%package     -n %{name}+serde
Summary:        Date and time library - feature "serde"
Provides:       crate(%{pkgname}/serde) = %{version}
Requires:       crate(%{pkgname}) = %{version}
Requires:       crate(deranged-0.5/serde) >= 0.5.8
Requires:       crate(serde-core-1) >= 1.0.220
Requires:       crate(time-macros-0.2/serde) >= 0.2.32

%description -n %{name}+serde
This package pulls in the dependencies for the "serde" feature of the time
crate.

%package     -n %{name}+serde-human-readable
Summary:        Date and time library - feature "serde-human-readable" and 1 more
Provides:       crate(%{pkgname}/serde-human-readable) = %{version}
Provides:       crate(%{pkgname}/serde-well-known) = %{version}
Requires:       crate(%{pkgname}) = %{version}
Requires:       crate(%{pkgname}/formatting) = %{version}
Requires:       crate(%{pkgname}/parsing) = %{version}
Requires:       crate(%{pkgname}/serde) = %{version}

%description -n %{name}+serde-human-readable
This package pulls in the dependencies for the "serde-human-readable"
feature of the time crate.

It also provides the "serde-well-known" feature.

%package     -n %{name}+wasm-bindgen
Summary:        Date and time library - feature "wasm-bindgen"
Provides:       crate(%{pkgname}/wasm-bindgen) = %{version}
Requires:       crate(%{pkgname}) = %{version}
Requires:       crate(js-sys-0.3/default) >= 0.3.58

%description -n %{name}+wasm-bindgen
This package pulls in the dependencies for the "wasm-bindgen" feature of
the time crate.

%files
%license LICENSE-Apache
%license LICENSE-MIT
%{_datadir}/cargo/registry/%{crate_name}-%{version}/

%changelog
%autochangelog
