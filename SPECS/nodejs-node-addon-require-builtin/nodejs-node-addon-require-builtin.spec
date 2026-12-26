# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
# SPDX-FileContributor: chainsx <chainsx@outlook.com>
#
# SPDX-License-Identifier: MulanPSL-2.0

Name:           nodejs-node-addon-require-builtin
Version:        0.1.10
Release:        %autorelease
Summary:        Node-API addon with runtime probing for internal access (unrestricted require-builtin variant).
License:        MIT
URL:            https://github.com/deepseek-ai/dsh-node-addon-require-builtin
VCS:            git:https://github.com/deepseek-ai/dsh-node-addon-require-builtin.git
#!RemoteAsset:  sha256:1f56a63d69fa66c8cefdddc1d65285473678574368ad4c5449cc5a1820ceaf34
Source0:        https://registry.npmjs.org/node-addon-require-builtin/-/node-addon-require-builtin-0.1.10.tgz
Provides:       npm(node-addon-require-builtin) = 0.1.10
BuildArch:      noarch

BuildRequires:  nodejs
Requires:       nodejs
BuildRequires:  npm(node-addon-native-custom-loader) = 0.1.10
Requires:       npm(node-addon-native-custom-loader) = 0.1.10

%description
Node-API addon with runtime probing for internal access (unrestricted require-builtin variant).

%prep
mkdir -p package
tar -xzf %{SOURCE0} -C package --strip-components=1
cd package

%build

%install
install -d -m 0755 %{buildroot}%{_prefix}/lib/node_modules
cp -a package/. %{buildroot}%{_prefix}/lib/node_modules/node-addon-require-builtin/

%check
test -f %{buildroot}%{_prefix}/lib/node_modules/node-addon-require-builtin/package.json

%files
%{_prefix}/lib/node_modules/node-addon-require-builtin

%changelog
%autochangelog
