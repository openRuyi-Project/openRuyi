# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
# SPDX-FileContributor: chainsx <chainsx@outlook.com>
#
# SPDX-License-Identifier: MulanPSL-2.0

Name:           nodejs-deepseek-ai-dsh-session-persistence
Version:        0.3.0~rc.5
Release:        %autorelease
Summary:        Abstract durable session persistence seam (ctx.sessionPersistence) for the DeepSeek Harness
License:        MIT
URL:            https://github.com/deepseek-ai/deepseek-harness
VCS:            git:https://github.com/deepseek-ai/deepseek-harness.git
#!RemoteAsset:  sha256:569236b2ccccaf5472fbcb4ca652003b631db215d26b1f514560a35278dc0e4c
Source0:        https://registry.npmjs.org/@deepseek-ai/dsh-session-persistence/-/dsh-session-persistence-0.3.0-rc.5.tgz
Provides:       npm(@deepseek-ai/dsh-session-persistence) = 0.3.0-rc.5
BuildArch:      noarch

BuildRequires:  nodejs
Requires:       nodejs
BuildRequires:  npm(@deepseek-ai/dsh-util-values) = 0.3.0-rc.5
BuildRequires:  npm(@deepseek-ai/cordis) = 4.2.1
BuildRequires:  npm(@deepseek-ai/dsh-session) = 0.3.0-rc.5
BuildRequires:  npm(@deepseek-ai/dsh-timeout) = 0.3.0-rc.5
Requires:       npm(@deepseek-ai/dsh-util-values) = 0.3.0-rc.5
Requires:       npm(@deepseek-ai/cordis) = 4.2.1
Requires:       npm(@deepseek-ai/dsh-session) = 0.3.0-rc.5
Requires:       npm(@deepseek-ai/dsh-timeout) = 0.3.0-rc.5

%description
Abstract durable session persistence seam (ctx.sessionPersistence) for the DeepSeek Harness

%prep
mkdir -p package
tar -xzf %{SOURCE0} -C package --strip-components=1
cd package

%build

%install
install -d -m 0755 %{buildroot}%{_prefix}/lib/node_modules/@deepseek-ai
cp -a package/. %{buildroot}%{_prefix}/lib/node_modules/@deepseek-ai/dsh-session-persistence/

%check
test -f %{buildroot}%{_prefix}/lib/node_modules/@deepseek-ai/dsh-session-persistence/package.json

%files
%{_prefix}/lib/node_modules/@deepseek-ai/dsh-session-persistence

%changelog
%autochangelog
