# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
# SPDX-FileContributor: chainsx <chainsx@outlook.com>
#
# SPDX-License-Identifier: MulanPSL-2.0

Name:           nodejs-img-colour
Version:        1.1.0
Release:        %autorelease
Summary:        The ESM-only 'color' package made compatible for use with CommonJS runtimes
License:        MIT
URL:            https://github.com/lovell/colour
VCS:            git:https://github.com/lovell/colour.git
#!RemoteAsset:  sha256:7594086a47d0a67e5609cfcffd50a5bab25c60b99b5a4feef86c7eff45bcc6a2
Source0:        https://registry.npmjs.org/@img/colour/-/colour-1.1.0.tgz
Provides:       npm(@img/colour) = 1.1.0
BuildArch:      noarch

BuildRequires:  nodejs
Requires:       nodejs

%description
The ESM-only 'color' package made compatible for use with CommonJS runtimes

%prep
mkdir -p package
tar -xzf %{SOURCE0} -C package --strip-components=1
cd package

%build

%install
install -d -m 0755 %{buildroot}%{_prefix}/lib/node_modules/@img
cp -a package/. %{buildroot}%{_prefix}/lib/node_modules/@img/colour/

%check
test -f %{buildroot}%{_prefix}/lib/node_modules/@img/colour/package.json

%files
%{_prefix}/lib/node_modules/@img/colour

%changelog
%autochangelog
