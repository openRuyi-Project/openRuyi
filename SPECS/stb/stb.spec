# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
# SPDX-FileContributor: Li Guan <guanli.oerv@isrc.iscas.ac.cn>
#
# SPDX-License-Identifier: MulanPSL-2.0

%global commit 31c1ad37456438565541f4919958214b6e762fb4

Name:           stb
Version:        0+git20260415.31c1ad3
Release:        %autorelease
Summary:        stb single-file public domain libraries for C/C++
License:        MIT OR Unlicense
URL:            https://github.com/nothings/stb
#!RemoteAsset:  sha256:e4e3bba9c572a4a4148373a914d88ea0f0d11de8cc2c66739926e7eca0223319
Source:         https://github.com/nothings/stb/archive/%{commit}/stb-%{commit}.tar.gz
BuildArch:      noarch

%description
stb is a collection of single-file public domain libraries for C/C++.

%package        devel
Summary:        Development files for %{name}

%description    devel
The %{name}-devel package contains libraries and header files for
developing applications that use %{name}.

%prep
%autosetup -n stb-%{commit}

%build
cat <<EOF > stb.pc
prefix=/usr
includedir=\${prefix}/include/stb

Name: stb
Description: Single-file image and audio processing libraries for C/C++
Version: %{version}
Cflags: -I\${includedir}
EOF

%install
mkdir -p %{buildroot}%{_includedir}/stb
cp -p *.h *.c %{buildroot}%{_includedir}/stb/
mkdir -p %{buildroot}%{_datadir}/pkgconfig
cp -p stb.pc %{buildroot}%{_datadir}/pkgconfig/

%files devel
%license LICENSE
%doc README.md docs/
%{_includedir}/stb/
%{_datadir}/pkgconfig/stb.pc

%changelog
%autochangelog
