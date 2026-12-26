# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
# SPDX-FileContributor: chainsx <chainsx@outlook.com>
#
# SPDX-License-Identifier: MulanPSL-2.0

Name:           nodejs-js-yaml
Version:        4.3.3
Release:        %autorelease
Summary:        YAML 1.2 parser and serializer
License:        MIT
URL:            nodeca/js-yaml
VCS:            git:nodeca/js-yaml.git
#!RemoteAsset:  sha256:ca40e26d097f80361ad767a5ae6b52f459d5d68b0614e86cd1ef80915ea42361
Source0:        https://registry.npmjs.org/js-yaml/-/js-yaml-4.3.3.tgz
Provides:       npm(js-yaml) = 4.3.3
BuildArch:      noarch

BuildRequires:  nodejs
Requires:       nodejs
BuildRequires:  npm(argparse) = 2.0.1
Requires:       npm(argparse) = 2.0.1

%description
YAML 1.2 parser and serializer

%prep
mkdir -p package
tar -xzf %{SOURCE0} -C package --strip-components=1
cd package

%build

%install
install -d -m 0755 %{buildroot}%{_prefix}/lib/node_modules
cp -a package/. %{buildroot}%{_prefix}/lib/node_modules/js-yaml/

%check
test -f %{buildroot}%{_prefix}/lib/node_modules/js-yaml/package.json

%files
%{_prefix}/lib/node_modules/js-yaml

%changelog
%autochangelog
