# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
# SPDX-FileContributor: chainsx <chainsx@outlook.com>
#
# SPDX-License-Identifier: MulanPSL-2.0

Name:           nodejs-rrule
Version:        2.8.1
Release:        %autorelease
Summary:        JavaScript library for working with recurrence rules for calendar dates.
License:        BSD-3-Clause
URL:            https://github.com/jakubroztocil/rrule
VCS:            git:https://github.com/jakubroztocil/rrule.git
#!RemoteAsset:  sha256:01ec7c4e4d19fdc3ace1baee5bcb1e919ee824c229a8b50677c75dd345db5162
Source0:        https://registry.npmjs.org/rrule/-/rrule-2.8.1.tgz
Provides:       npm(rrule) = 2.8.1
BuildArch:      noarch

BuildRequires:  nodejs
Requires:       nodejs
BuildRequires:  npm(tslib) = 2.9.1
Requires:       npm(tslib) = 2.9.1

%description
JavaScript library for working with recurrence rules for calendar dates.

%prep
mkdir -p package
tar -xzf %{SOURCE0} -C package --strip-components=1
cd package

%build

%install
install -d -m 0755 %{buildroot}%{_prefix}/lib/node_modules
cp -a package/. %{buildroot}%{_prefix}/lib/node_modules/rrule/

%check
test -f %{buildroot}%{_prefix}/lib/node_modules/rrule/package.json

%files
%{_prefix}/lib/node_modules/rrule

%changelog
%autochangelog
