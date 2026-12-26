# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
# SPDX-FileContributor: chainsx <chainsx@outlook.com>
#
# SPDX-License-Identifier: MulanPSL-2.0

Name:           nodejs-node-addon-native-custom-loader
Version:        0.1.10
Release:        %autorelease
Summary:        Shared native binary loader for the node-addon-require-builtin and node-addon-internal-loader package families.
License:        MIT
URL:            https://github.com/deepseek-ai/dsh-node-addon-require-builtin
VCS:            git:https://github.com/deepseek-ai/dsh-node-addon-require-builtin.git
#!RemoteAsset:  sha256:02eac076f2ba246f3b8a53a8b55fcf67268a259f904fc52da1590df6a88295d6
Source0:        https://registry.npmjs.org/node-addon-native-custom-loader/-/node-addon-native-custom-loader-0.1.10.tgz
Provides:       npm(node-addon-native-custom-loader) = 0.1.10
BuildArch:      noarch

BuildRequires:  nodejs
Requires:       nodejs

%description
Shared native binary loader for the node-addon-require-builtin and node-addon-internal-loader package families.

%prep
mkdir -p package
tar -xzf %{SOURCE0} -C package --strip-components=1
cd package

%build

%install
install -d -m 0755 %{buildroot}%{_prefix}/lib/node_modules
cp -a package/. %{buildroot}%{_prefix}/lib/node_modules/node-addon-native-custom-loader/

%check
test -f %{buildroot}%{_prefix}/lib/node_modules/node-addon-native-custom-loader/package.json

%files
%{_prefix}/lib/node_modules/node-addon-native-custom-loader

%changelog
%autochangelog
