# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
# SPDX-FileContributor: chainsx <chainsx@outlook.com>
#
# SPDX-License-Identifier: MulanPSL-2.0

Name:           nodejs-restructure
Version:        3.0.2
Release:        %autorelease
Summary:        Declaratively encode and decode binary data
License:        MIT
URL:            https://github.com/devongovett/restructure
VCS:            git:https://github.com/devongovett/restructure.git
#!RemoteAsset:  sha256:4c100bdb203bf253fadb4c0ea2b6066da3da63493ee9c252ef73de4e4dfa397e
Source0:        https://registry.npmjs.org/restructure/-/restructure-3.0.2.tgz
Provides:       npm(restructure) = 3.0.2
BuildArch:      noarch

BuildRequires:  nodejs
Requires:       nodejs

%description
Declaratively encode and decode binary data

%prep
mkdir -p package
tar -xzf %{SOURCE0} -C package --strip-components=1
cd package

%build

%install
install -d -m 0755 %{buildroot}%{_prefix}/lib/node_modules
cp -a package/. %{buildroot}%{_prefix}/lib/node_modules/restructure/

%check
test -f %{buildroot}%{_prefix}/lib/node_modules/restructure/package.json

%files
%{_prefix}/lib/node_modules/restructure

%changelog
%autochangelog
