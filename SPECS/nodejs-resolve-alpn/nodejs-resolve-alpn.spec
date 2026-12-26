# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
# SPDX-FileContributor: chainsx <chainsx@outlook.com>
#
# SPDX-License-Identifier: MulanPSL-2.0

Name:           nodejs-resolve-alpn
Version:        1.2.1
Release:        %autorelease
Summary:        Detects the ALPN protocol
License:        MIT
URL:            https://github.com/szmarczak/resolve-alpn
VCS:            git:https://github.com/szmarczak/resolve-alpn.git
#!RemoteAsset:  sha256:516292bdacc4489b6a8840748434c13400c7629f62999e16eaf9381960217f5a
Source0:        https://registry.npmjs.org/resolve-alpn/-/resolve-alpn-1.2.1.tgz
Provides:       npm(resolve-alpn) = 1.2.1
BuildArch:      noarch

BuildRequires:  nodejs
Requires:       nodejs

%description
Detects the ALPN protocol

%prep
mkdir -p package
tar -xzf %{SOURCE0} -C package --strip-components=1
cd package

%build

%install
install -d -m 0755 %{buildroot}%{_prefix}/lib/node_modules
cp -a package/. %{buildroot}%{_prefix}/lib/node_modules/resolve-alpn/

%check
test -f %{buildroot}%{_prefix}/lib/node_modules/resolve-alpn/package.json

%files
%{_prefix}/lib/node_modules/resolve-alpn

%changelog
%autochangelog
