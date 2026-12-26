# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
# SPDX-FileContributor: chainsx <chainsx@outlook.com>
#
# SPDX-License-Identifier: MulanPSL-2.0

Name:           nodejs-deepseek-ai-dsh-util-time
Version:        0.3.0~rc.5
Release:        %autorelease
Summary:        Strict instant and IANA zone parsing, millisecond spans, and bounded Cron/RRULE recurrence arithmetic
License:        MIT
URL:            https://github.com/deepseek-ai/deepseek-harness
VCS:            git:https://github.com/deepseek-ai/deepseek-harness.git
#!RemoteAsset:  sha256:f9520b30931c1b7bc01f59af0e13f8b08b7aafec3ea17e3f7feab308ae6cc588
Source0:        https://registry.npmjs.org/@deepseek-ai/dsh-util-time/-/dsh-util-time-0.3.0-rc.5.tgz
Provides:       npm(@deepseek-ai/dsh-util-time) = 0.3.0-rc.5
BuildArch:      noarch

BuildRequires:  nodejs
Requires:       nodejs
BuildRequires:  npm(@js-temporal/polyfill) = 0.5.1
BuildRequires:  npm(rrule) = 2.8.1
BuildRequires:  npm(@deepseek-ai/cordis) = 4.2.1
Requires:       npm(@js-temporal/polyfill) = 0.5.1
Requires:       npm(rrule) = 2.8.1
Requires:       npm(@deepseek-ai/cordis) = 4.2.1

%description
Strict instant and IANA zone parsing, millisecond spans, and bounded Cron/RRULE recurrence arithmetic

%prep
mkdir -p package
tar -xzf %{SOURCE0} -C package --strip-components=1
cd package

%build

%install
install -d -m 0755 %{buildroot}%{_prefix}/lib/node_modules/@deepseek-ai
cp -a package/. %{buildroot}%{_prefix}/lib/node_modules/@deepseek-ai/dsh-util-time/

%check
test -f %{buildroot}%{_prefix}/lib/node_modules/@deepseek-ai/dsh-util-time/package.json

%files
%{_prefix}/lib/node_modules/@deepseek-ai/dsh-util-time

%changelog
%autochangelog
