# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
# SPDX-FileContributor: chainsx <chainsx@outlook.com>
#
# SPDX-License-Identifier: MulanPSL-2.0

Name:           nodejs-deepseek-ai-dsh-session-format-v0-to-v1
Version:        0.3.0~rc.5
Release:        %autorelease
Summary:        Frozen released-v0 Session codec and identity migration to v1
License:        MIT
URL:            https://github.com/deepseek-ai/deepseek-harness
VCS:            git:https://github.com/deepseek-ai/deepseek-harness.git
#!RemoteAsset:  sha256:df1054a03634de2ca204bd768af05ae3bd0aacd10c30d0b9cf85917bd2f20717
Source0:        https://registry.npmjs.org/@deepseek-ai/dsh-session-format-v0-to-v1/-/dsh-session-format-v0-to-v1-0.3.0-rc.5.tgz
Provides:       npm(@deepseek-ai/dsh-session-format-v0-to-v1) = 0.3.0-rc.5
BuildArch:      noarch

BuildRequires:  nodejs
Requires:       nodejs
BuildRequires:  npm(@deepseek-ai/dsh-session-format) = 0.3.0-rc.5
BuildRequires:  npm(@deepseek-ai/dsh-util-time) = 0.3.0-rc.5
BuildRequires:  npm(@deepseek-ai/dsh-util-values) = 0.3.0-rc.5
BuildRequires:  npm(@deepseek-ai/cordis) = 4.2.1
Requires:       npm(@deepseek-ai/dsh-session-format) = 0.3.0-rc.5
Requires:       npm(@deepseek-ai/dsh-util-time) = 0.3.0-rc.5
Requires:       npm(@deepseek-ai/dsh-util-values) = 0.3.0-rc.5
Requires:       npm(@deepseek-ai/cordis) = 4.2.1

%description
Frozen released-v0 Session codec and identity migration to v1

%prep
mkdir -p package
tar -xzf %{SOURCE0} -C package --strip-components=1
cd package

%build

%install
install -d -m 0755 %{buildroot}%{_prefix}/lib/node_modules/@deepseek-ai
cp -a package/. %{buildroot}%{_prefix}/lib/node_modules/@deepseek-ai/dsh-session-format-v0-to-v1/

%check
test -f %{buildroot}%{_prefix}/lib/node_modules/@deepseek-ai/dsh-session-format-v0-to-v1/package.json

%files
%{_prefix}/lib/node_modules/@deepseek-ai/dsh-session-format-v0-to-v1

%changelog
%autochangelog
