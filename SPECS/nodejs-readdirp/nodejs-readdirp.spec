# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
# SPDX-FileContributor: chainsx <chainsx@outlook.com>
#
# SPDX-License-Identifier: MulanPSL-2.0

Name:           nodejs-readdirp
Version:        5.1.1
Release:        %autorelease
Summary:        Recursive version of fs.readdir with small RAM & CPU footprint
License:        MIT
URL:            https://github.com/paulmillr/readdirp
VCS:            git:https://github.com/paulmillr/readdirp.git
#!RemoteAsset:  sha256:6079a0cb2124012dbebce092467bd99c1e1cefe57fa87be0ed9a4abe71f0de6e
Source0:        https://registry.npmjs.org/readdirp/-/readdirp-5.1.1.tgz
Provides:       npm(readdirp) = 5.1.1
BuildArch:      noarch

BuildRequires:  nodejs
Requires:       nodejs

%description
Recursive version of fs.readdir with small RAM & CPU footprint

%prep
mkdir -p package
tar -xzf %{SOURCE0} -C package --strip-components=1
cd package

%build

%install
install -d -m 0755 %{buildroot}%{_prefix}/lib/node_modules
cp -a package/. %{buildroot}%{_prefix}/lib/node_modules/readdirp/

%check
test -f %{buildroot}%{_prefix}/lib/node_modules/readdirp/package.json

%files
%{_prefix}/lib/node_modules/readdirp

%changelog
%autochangelog
