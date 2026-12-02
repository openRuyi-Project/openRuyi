# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
#
# SPDX-License-Identifier: MulanPSL-2.0

%global crate_name icu_segmenter
%global full_version 2.4.0
%global pkgname icu-segmenter-2

Name:           rust-icu-segmenter-2
Version:        2.4.0
Release:        %autorelease
Summary:        Rust crate "icu_segmenter"
License:        Unicode-3.0
URL:            https://icu4x.unicode.org
#!RemoteAsset:  sha256:61b195dc605f81aa181bec9b3bd14e26cc71b903e4644f6af578ca9772c7a710
Source:         https://static.crates.io/crates/%{crate_name}/%{full_version}/download#/%{name}-%{version}.tar.gz
BuildArch:      noarch
BuildSystem:    rustcrates

BuildRequires:  rust-rpm-macros

Requires:       crate(icu-collections-2) >= 2.4.0
Requires:       crate(icu-provider-2) >= 2.4.0
Requires:       crate(potential-utf-0.1/alloc) >= 0.1.3
Requires:       crate(potential-utf-0.1/zerovec) >= 0.1.3
Requires:       crate(smallvec-1) >= 1.10.0
Requires:       crate(utf8-iter-1) >= 1.0.4
Requires:       crate(zerotrie-0.2/yoke) >= 0.2.5
Requires:       crate(zerotrie-0.2/zerofrom) >= 0.2.5
Requires:       crate(zerovec-0.11/alloc) >= 0.11.9
Requires:       crate(zerovec-0.11/yoke) >= 0.11.9

Provides:       crate(%{pkgname}) = %{version}
Provides:       crate(%{pkgname}/unstable) = %{version}

%description
Source code for takopackized Rust crate "icu_segmenter"

%package     -n %{name}+compiled-data
Summary:        Unicode line breaking and text segmentation algorithms for text boundaries analysis - feature "compiled_data"
Requires:       crate(%{pkgname}) = %{version}
Requires:       crate(icu-locale-fallback-2) >= 2.4.0
Requires:       crate(icu-locale-fallback-2/compiled-data) >= 2.4.0
Requires:       crate(icu-provider-2/baked) >= 2.4.0
Requires:       crate(icu-segmenter-data-2) >= 2.4.0
Provides:       crate(%{pkgname}/compiled-data) = %{version}

%description -n %{name}+compiled-data
This metapackage enables feature "compiled_data" for the Rust icu_segmenter crate, by pulling in any additional dependencies needed by that feature.

%package     -n %{name}+datagen
Summary:        Unicode line breaking and text segmentation algorithms for text boundaries analysis - feature "datagen"
Requires:       crate(%{pkgname}) = %{version}
Requires:       crate(%{pkgname}/serde) = %{version}
Requires:       crate(databake-0.2/derive) >= 0.2.0
Requires:       crate(icu-collections-2/databake) >= 2.4.0
Requires:       crate(icu-provider-2/export) >= 2.4.0
Requires:       crate(potential-utf-0.1/alloc) >= 0.1.3
Requires:       crate(potential-utf-0.1/databake) >= 0.1.3
Requires:       crate(potential-utf-0.1/zerovec) >= 0.1.3
Requires:       crate(zerotrie-0.2/databake) >= 0.2.5
Requires:       crate(zerotrie-0.2/yoke) >= 0.2.5
Requires:       crate(zerotrie-0.2/zerofrom) >= 0.2.5
Requires:       crate(zerovec-0.11/alloc) >= 0.11.9
Requires:       crate(zerovec-0.11/databake) >= 0.11.9
Requires:       crate(zerovec-0.11/yoke) >= 0.11.9
Provides:       crate(%{pkgname}/datagen) = %{version}

%description -n %{name}+datagen
This metapackage enables feature "datagen" for the Rust icu_segmenter crate, by pulling in any additional dependencies needed by that feature.

%package     -n %{name}+default
Summary:        Unicode line breaking and text segmentation algorithms for text boundaries analysis - feature "default"
Requires:       crate(%{pkgname}) = %{version}
Requires:       crate(%{pkgname}/auto) = %{version}
Requires:       crate(%{pkgname}/compiled-data) = %{version}
Provides:       crate(%{pkgname}/default) = %{version}

%description -n %{name}+default
This metapackage enables feature "default" for the Rust icu_segmenter crate, by pulling in any additional dependencies needed by that feature.

%package     -n %{name}+lstm
Summary:        Unicode line breaking and text segmentation algorithms for text boundaries analysis - feature "lstm" and 1 more
Requires:       crate(%{pkgname}) = %{version}
Requires:       crate(core-maths-0.1) >= 0.1.0
Provides:       crate(%{pkgname}/auto) = %{version}
Provides:       crate(%{pkgname}/lstm) = %{version}

%description -n %{name}+lstm
This metapackage enables feature "lstm" for the Rust icu_segmenter crate, by pulling in any additional dependencies needed by that feature.

Additionally, this package also provides the "auto" feature.

%package     -n %{name}+serde
Summary:        Unicode line breaking and text segmentation algorithms for text boundaries analysis - feature "serde"
Requires:       crate(%{pkgname}) = %{version}
Requires:       crate(icu-collections-2/serde) >= 2.4.0
Requires:       crate(icu-provider-2/serde) >= 2.4.0
Requires:       crate(potential-utf-0.1/alloc) >= 0.1.3
Requires:       crate(potential-utf-0.1/serde) >= 0.1.3
Requires:       crate(potential-utf-0.1/zerovec) >= 0.1.3
Requires:       crate(serde-1/alloc) >= 1.0.220
Requires:       crate(serde-1/derive) >= 1.0.220
Requires:       crate(zerotrie-0.2/serde) >= 0.2.5
Requires:       crate(zerotrie-0.2/yoke) >= 0.2.5
Requires:       crate(zerotrie-0.2/zerofrom) >= 0.2.5
Requires:       crate(zerovec-0.11/alloc) >= 0.11.9
Requires:       crate(zerovec-0.11/serde) >= 0.11.9
Requires:       crate(zerovec-0.11/yoke) >= 0.11.9
Provides:       crate(%{pkgname}/serde) = %{version}

%description -n %{name}+serde
This metapackage enables feature "serde" for the Rust icu_segmenter crate, by pulling in any additional dependencies needed by that feature.

%files
%{_datadir}/cargo/registry/%{crate_name}-%{version}/

%changelog
%autochangelog
