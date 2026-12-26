# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
# SPDX-FileContributor: chainsx <chainsx@outlook.com>
#
# SPDX-License-Identifier: MulanPSL-2.0

Name:           nodejs-fuzzysort
Version:        4.0.2
Release:        %autorelease
Summary:        Fast SublimeText-like fuzzy search for JavaScript
License:        MIT
URL:            https://github.com/farzher/fuzzysort
VCS:            git:https://github.com/farzher/fuzzysort.git
#!RemoteAsset:  sha256:c13982f801927ccf22ee258938811b88fcc4f8f7a38a833205421a443b367eac
Source0:        https://registry.npmjs.org/fuzzysort/-/fuzzysort-4.0.2.tgz
Provides:       npm(fuzzysort) = 4.0.2
BuildArch:      noarch

BuildRequires:  nodejs
Requires:       nodejs

%description
Fast SublimeText-like fuzzy search for JavaScript

%prep
mkdir -p package
tar -xzf %{SOURCE0} -C package --strip-components=1
cd package

%build

%install
install -d -m 0755 %{buildroot}%{_prefix}/lib/node_modules
cp -a package/. %{buildroot}%{_prefix}/lib/node_modules/fuzzysort/

%check
test -f %{buildroot}%{_prefix}/lib/node_modules/fuzzysort/package.json

%files
%{_prefix}/lib/node_modules/fuzzysort

%changelog
%autochangelog
