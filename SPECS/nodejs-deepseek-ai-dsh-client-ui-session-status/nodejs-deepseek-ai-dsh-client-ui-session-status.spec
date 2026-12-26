# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
# SPDX-FileContributor: chainsx <chainsx@outlook.com>
#
# SPDX-License-Identifier: MulanPSL-2.0

Name:           nodejs-deepseek-ai-dsh-client-ui-session-status
Version:        0.3.0~rc.5
Release:        %autorelease
Summary:        Client Session status table over Host reading records: running state, the effective pending interaction, and read or unread reminders shared by clients of one Host
License:        MIT
URL:            https://github.com/deepseek-ai/deepseek-harness
VCS:            git:https://github.com/deepseek-ai/deepseek-harness.git
#!RemoteAsset:  sha256:fa85d0951d061d1fb240627874cc385ab965e98660542623a1562457723504ed
Source0:        https://registry.npmjs.org/@deepseek-ai/dsh-client-ui-session-status/-/dsh-client-ui-session-status-0.3.0-rc.5.tgz
Provides:       npm(@deepseek-ai/dsh-client-ui-session-status) = 0.3.0-rc.5
BuildArch:      noarch

BuildRequires:  nodejs
Requires:       nodejs
BuildRequires:  npm(@deepseek-ai/dsh-deque) = 0.3.0-rc.5
BuildRequires:  npm(@deepseek-ai/dsh-typert-protocol) = 0.3.0-rc.5
BuildRequires:  npm(zod) = 4.6.6
BuildRequires:  npm(@deepseek-ai/cordis) = 4.2.1
Requires:       npm(@deepseek-ai/dsh-deque) = 0.3.0-rc.5
Requires:       npm(@deepseek-ai/dsh-typert-protocol) = 0.3.0-rc.5
Requires:       npm(zod) = 4.6.6
Requires:       npm(@deepseek-ai/cordis) = 4.2.1

%description
Client Session status table over Host reading records: running state, the effective pending interaction, and read or unread reminders shared by clients of one Host

%prep
mkdir -p package
tar -xzf %{SOURCE0} -C package --strip-components=1
cd package

%build

%install
install -d -m 0755 %{buildroot}%{_prefix}/lib/node_modules/@deepseek-ai
cp -a package/. %{buildroot}%{_prefix}/lib/node_modules/@deepseek-ai/dsh-client-ui-session-status/

%check
test -f %{buildroot}%{_prefix}/lib/node_modules/@deepseek-ai/dsh-client-ui-session-status/package.json

%files
%{_prefix}/lib/node_modules/@deepseek-ai/dsh-client-ui-session-status

%changelog
%autochangelog
