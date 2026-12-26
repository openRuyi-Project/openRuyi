# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
# SPDX-FileContributor: chainsx <chainsx@outlook.com>
#
# SPDX-License-Identifier: MulanPSL-2.0

Name:           nodejs-deepseek-ai-node-addon-system
Version:        0.1.2
Release:        %autorelease
Summary:        Prebuilt system primitives: a Linux Landlock launcher and asynchronous POSIX flock through stable Node-API
License:        BSD-3-Clause
URL:            https://github.com/deepseek-harness/deepseek-harness
VCS:            git:https://github.com/deepseek-harness/deepseek-harness.git
#!RemoteAsset:  sha256:a1e9f8122065ca9e1de5dcd31718d9b36f83c34756a312a2e0a3e31a77b52975
Source0:        https://registry.npmjs.org/@deepseek-ai/node-addon-system/-/node-addon-system-0.1.2.tgz
Provides:       npm(@deepseek-ai/node-addon-system) = 0.1.2
BuildArch:      noarch

BuildRequires:  nodejs
Requires:       nodejs

%description
Prebuilt system primitives: a Linux Landlock launcher and asynchronous POSIX flock through stable Node-API

%prep
mkdir -p package
tar -xzf %{SOURCE0} -C package --strip-components=1
cd package

%build

%install
install -d -m 0755 %{buildroot}%{_prefix}/lib/node_modules/@deepseek-ai
cp -a package/. %{buildroot}%{_prefix}/lib/node_modules/@deepseek-ai/node-addon-system/

%check
test -f %{buildroot}%{_prefix}/lib/node_modules/@deepseek-ai/node-addon-system/package.json

%files
%{_prefix}/lib/node_modules/@deepseek-ai/node-addon-system

%changelog
%autochangelog
