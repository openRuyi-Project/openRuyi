# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
# SPDX-FileContributor: chainsx <chainsx@outlook.com>
#
# SPDX-License-Identifier: MulanPSL-2.0

Name:           nodejs-yoctocolors
Version:        2.2.0
Release:        %autorelease
Summary:        The smallest and fastest command-line coloring package on the internet
License:        MIT
URL:            sindresorhus/yoctocolors
VCS:            git:sindresorhus/yoctocolors.git
#!RemoteAsset:  sha256:9563b413f5bec0ff9037de04b7b38c4ab75ee6aa6adca83cd772bcca71fb8f26
Source0:        https://registry.npmjs.org/yoctocolors/-/yoctocolors-2.2.0.tgz
Provides:       npm(yoctocolors) = 2.2.0
BuildArch:      noarch

BuildRequires:  nodejs
Requires:       nodejs

%description
The smallest and fastest command-line coloring package on the internet

%prep
mkdir -p package
tar -xzf %{SOURCE0} -C package --strip-components=1
cd package

%build

%install
install -d -m 0755 %{buildroot}%{_prefix}/lib/node_modules
cp -a package/. %{buildroot}%{_prefix}/lib/node_modules/yoctocolors/

%check
test -f %{buildroot}%{_prefix}/lib/node_modules/yoctocolors/package.json

%files
%{_prefix}/lib/node_modules/yoctocolors

%changelog
%autochangelog
