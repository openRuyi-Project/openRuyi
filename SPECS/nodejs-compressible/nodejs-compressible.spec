# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
# SPDX-FileContributor: chainsx <chainsx@outlook.com>
#
# SPDX-License-Identifier: MulanPSL-2.0

Name:           nodejs-compressible
Version:        2.0.18
Release:        %autorelease
Summary:        Compressible Content-Type / mime checking
License:        MIT
URL:            jshttp/compressible
VCS:            git:jshttp/compressible.git
#!RemoteAsset:  sha256:b28f28db398a016a3d96812a67a1ae05e29afc22b3ff50da06ff0803ba0a88c7
Source0:        https://registry.npmjs.org/compressible/-/compressible-2.0.18.tgz
Provides:       npm(compressible) = 2.0.18
BuildArch:      noarch

BuildRequires:  nodejs
Requires:       nodejs
BuildRequires:  npm(mime-db) = 1.54.0
Requires:       npm(mime-db) = 1.54.0

%description
Compressible Content-Type / mime checking

%prep
mkdir -p package
tar -xzf %{SOURCE0} -C package --strip-components=1
cd package

%build

%install
install -d -m 0755 %{buildroot}%{_prefix}/lib/node_modules
cp -a package/. %{buildroot}%{_prefix}/lib/node_modules/compressible/

%check
test -f %{buildroot}%{_prefix}/lib/node_modules/compressible/package.json

%files
%{_prefix}/lib/node_modules/compressible

%changelog
%autochangelog
