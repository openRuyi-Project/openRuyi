# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
# SPDX-FileContributor: chainsx <chainsx@outlook.com>
#
# SPDX-License-Identifier: MulanPSL-2.0

Name:           nodejs-yaml
Version:        2.9.1
Release:        %autorelease
Summary:        JavaScript parser and stringifier for YAML
License:        ISC
URL:            github:eemeli/yaml
VCS:            git:github:eemeli/yaml.git
#!RemoteAsset:  sha256:56b8d00ce0f8c0d49ba525ddf3eea6c48c1cf34d13cda51a746405cf247c1729
Source0:        https://registry.npmjs.org/yaml/-/yaml-2.9.1.tgz
Provides:       npm(yaml) = 2.9.1
BuildArch:      noarch

BuildRequires:  nodejs
Requires:       nodejs

%description
JavaScript parser and stringifier for YAML

%prep
mkdir -p package
tar -xzf %{SOURCE0} -C package --strip-components=1
cd package

%build

%install
install -d -m 0755 %{buildroot}%{_prefix}/lib/node_modules
cp -a package/. %{buildroot}%{_prefix}/lib/node_modules/yaml/

%check
test -f %{buildroot}%{_prefix}/lib/node_modules/yaml/package.json

%files
%{_prefix}/lib/node_modules/yaml

%changelog
%autochangelog
